---
title: "第23章 技術解説：フレームワークは何をしてくれるのか"
sidebar:
  order: 23
---

最後の章では、React と Vue で「ほんだな」の小さな版を作ったサンプルを見ながら、フレームワークが何をしてくれるのかを、ここまで自分で作ってきた仕組みと対応させて説明します。

この章のサンプル：`examples/frameworks/react.html`、`examples/frameworks/vue.html`

## フレームワークとは

フロントエンドフレームワークは、「データ（状態）から画面を作る」ための仕組みと決まりごとをまとめたものです。代表的なものに、次のようなものがあります。

| 名前 | 特徴 |
|---|---|
| React | Meta（旧 Facebook）が開発。世界で最も広く使われている。JavaScript の中に HTML のような書き方（JSX）で画面を書く |
| Vue | HTML に近い「テンプレート」で画面を書く。日本でも人気が高い |
| Svelte | 書いたコードを、事前に効率のよい命令的なコードに変換する |

どれも、第20章・第21章で作った「state を変えたら、画面がそれに合わせて作り直される」という考え方が土台にあります。

## 「ほんだな」を React で書く

教材の `examples/frameworks/react.html` を開いてみてください。第21章の「ほんだな」から、追加・絞り込み・読んだの切り替えだけを取り出して、React で作ったものです。

![React版の「ほんだな」](../../../assets/images/frontend-basics/23-react.png)

React のコードは、ふつうは JSX という書き方で書きます。ここでは、ブラウザだけで動かすために `htm` という道具で JSX に近い書き方をしていますが、本来の JSX で書くと、本のカードは次のようになります。

```jsx
function BookCard({ book, onToggle }) {
  const isDone = book.status === "done";
  return (
    <article className={"book " + (isDone ? "is-done" : "")}>
      <div>
        <h3>{book.title}</h3>
        <p>{book.author}</p>
      </div>
      <button aria-pressed={isDone} onClick={() => onToggle(book.id)}>
        {isDone ? "読んだ" : "読みたい"}
      </button>
    </article>
  );
}
```

第19章で作った `BookCard` と見比べてみてください。

```js
// 第19章〜第21章で作った BookCard（一部）
export function BookCard({ book }) {
  const isDone = book.status === "done";
  return `
    <article class="book ${isDone ? "is-done" : ""}">
      <h3 class="book-title">${escapeHTML(book.title)}</h3>
      ...
    </article>
  `;
}
```

「データ（props）を受け取って、見た目を返す関数」という形は、まったく同じです。ちがうのは、文字列ではなく JSX で見た目を書いていること、`escapeHTML` がないこと、クリックの処理（`onClick`）を見た目と一緒に書いていることくらいです。

アプリ全体は、次のようになっています。

```jsx
function App() {
  const [books, setBooks] = useState(initialBooks);
  const [filter, setFilter] = useState("all");

  const visibleBooks = books.filter((book) => filter === "all" || book.status === filter);

  function toggle(id) {
    setBooks(books.map((book) =>
      book.id === id ? { ...book, status: book.status === "done" ? "want" : "done" } : book
    ));
  }

  return (
    <>
      {/* 絞り込みボタンなど */}
      {visibleBooks.length === 0
        ? <p className="message">条件に合う本がありません。</p>
        : visibleBooks.map((book) => <BookCard key={book.id} book={book} onToggle={toggle} />)}
    </>
  );
}
```

`toggle` の中身は、第20章の `toggleBook` とほぼ同じです。`visibleBooks` は第21章の `getVisibleBooks`、最後の条件分岐は第21章の `BookListArea` にあたります。

## 自分で作った仕組みとの対応

ここまで作ってきた仕組みは、React や Vue では次のように呼ばれます。

| この本で作ったもの | React | Vue | 章 |
|---|---|---|---|
| 部品の関数（`BookCard`） | コンポーネント | コンポーネント | 第19章 |
| 部品に渡すデータ（`{ book }`） | props | props | 第19章 |
| `state` と `setState` | `useState` | `ref`、`reactive` | 第20章 |
| `render()` を呼ぶこと | 自動（state が変わると React が描き直す） | 自動（データが変わると Vue が描き直す） | 第20章 |
| `map` で一覧を作る | `map` と `key` | `v-for` と `:key` | 第17章 |
| 条件で表示を切り替える | `? :` や `&&` | `v-if` / `v-else` | 第21章 |
| state から計算する値（`getVisibleBooks`） | ふつうの変数、`useMemo` | `computed` | 第21章 |
| イベントの委任と `data-` 属性 | `onClick={...}` | `@click="..."` | 第20章 |
| `escapeHTML` | 自動 | 自動 | 第17章 |
| `import` / `export` でファイルを分ける | 同じ | 同じ（`.vue` ファイル） | 第19章 |

この本を最後まで進めた人は、この表の左の列を、すべて自分の手で作ったことになります。React や Vue を学ぶときは、新しいことを覚えるというより、「あれを、この書き方で書くのか」と対応づけていけるはずです。

## フレームワークが解決してくれること

第22章で挙げた「自作の仕組みに残っている問題」を、フレームワークがどう解決しているかを見てみましょう。

### 問題1・2：作り直すと操作が消える、変わっていない部分まで作り直す

React は、state が変わると、まず新しい画面の「設計図」（仮想 DOM と呼ばれる、軽いデータ）を作ります。そして、前の設計図と比べて、ちがう部分だけを本物の DOM に反映します。この比べる処理を「差分検出」と呼びます。

Vue や Svelte は、「どのデータが、画面のどこで使われているか」をあらかじめ記録しておき、データが変わったら、その場所だけを書き換えます。

どちらの方法でも、変わっていない入力欄やメモの開け閉めは、そのまま残ります。`examples/frameworks/react.html` の追加欄に文字を打ってみてください。1文字ごとに state が変わって画面が描き直されていますが、カーソルは消えません。

一覧を作るときに `key` を指定するのは、この比べる処理のためです。`key={book.id}` と書くと、React は「並び替えても、この要素はこの本のカードだ」とわかるので、要素を作り直さずに移動させます。

### 問題3：安全対策

JSX や Vue のテンプレートで `{book.title}` のように値を埋め込むと、フレームワークが自動で文字として安全に扱います。`escapeHTML` を書き忘れる心配がありません。

### 問題4：setState の呼び忘れ

React では、state は `useState` が返す関数（`setBooks` など）でしか変えられない仕組みになっています。Vue では、データを直接書き換えても、Vue がそれに気づいて画面を描き直します（`vue.html` の `toggle` では、`book.status = ...` と直接書き換えています）。

### 問題5：HTML を文字で書いている

JSX や Vue のテンプレートは、エディタや開発ツールが理解できる書き方です。タグの閉じ忘れや、存在しない部品の名前などを、書いている途中で教えてくれます。

### 問題6：部品が自分の状態を持てない

React の `useState` や Vue の `ref` は、部品ごとに使えます。読書タイマーなら、`Timer` という部品の中だけで経過時間を持てます。アプリ全体の state にすべてを入れる必要はありません。

### そのほかの助け

フレームワークのまわりには、アプリ作りを助ける道具がそろっています。

| 道具 | 役割 |
|---|---|
| Vite などのビルドツール | JSX や `.vue` ファイルを、ブラウザが読める JavaScript に変換する。書き換えると、すぐにブラウザに反映する |
| ルーター | 1つの HTML の中で、複数のページを切り替える |
| TypeScript | 変数に入る値の種類をチェックし、まちがいを事前に見つける |
| テストの道具 | 部品が正しく動くかを、自動で確かめる |
| 部品のライブラリ | ボタン、日付選択、表などの部品が、作られた状態で手に入る |

## フレームワークの費用

良いことばかりではありません。フレームワークを使うと、次のような負担も増えます。

| 負担 | 内容 |
|---|---|
| 覚えること | フレームワークの書き方、決まりごと、まわりの道具 |
| 準備 | Node.js、ビルドツール、たくさんのパッケージ |
| 更新 | フレームワークや道具のバージョンアップへの対応 |
| 読み込みの重さ | フレームワーク自体の JavaScript を、利用者のブラウザが読み込む必要がある |

## フレームワークを使うべきとき

| こんなとき | おすすめ |
|---|---|
| 文章や画像が中心で、動きは少しだけのページ（会社案内、ブログ、作品紹介など） | HTML と CSS。必要なところだけ JavaScript。Astro のような、静的なページを作る道具も向いている |
| 小さなツール（1画面で、状態が少ない） | フレームワークなしでも十分。この本の作り方で作れる |
| 状態が多く、画面がデータに合わせて複雑に変わるアプリ | フレームワークを使う |
| 複数人で、長い期間かけて育てるアプリ | フレームワークを使う。決まりごとがあることで、チームで書き方をそろえやすい |

第4章の `popover` や、第8章の `:has()` で見たように、HTML と CSS だけでできることは年々増えています。「まずは HTML と CSS でできないか考え、足りないところを JavaScript で補い、それでも複雑になったらフレームワークを使う」という順番で考えると、作るものに合った道具を選べます。

## 次のステップ

この本で、フレームワークを学ぶための土台ができました。次は、実際にフレームワークを使って何かを作ってみましょう。

React と TypeScript でゲームを作る本は、こちらです。この本で作った「state を変えると画面が変わる」仕組みが、そのまま出てきます。

https://books.crssrds.jp/react-2048-tutorial/

Astro で、HTML と CSS を中心にしたサイトを作る本は、こちらです。

https://books.crssrds.jp/astro-website-tutorial/

HTML、CSS、JavaScript の書き方を調べるときは、MDN Web Docs が信頼できる情報源です。日本語のページもあります。

https://developer.mozilla.org/ja/

この本で取り込んだ学習ロードマップのページにも、テーマごとの短い例があります。復習に使ってください。

https://works.crssrds.jp/learn/frontend/

最後まで読んでいただき、ありがとうございました。
