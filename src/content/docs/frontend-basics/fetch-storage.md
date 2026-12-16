---
title: "第18章 作品づくり：データを読み込んで、保存する"
sidebar:
  order: 18
---

第17章では、本のデータを `app.js` の中に直接書きました。この章では、データを別のファイル（JSON）に移して読み込むようにし、追加した本をブラウザに保存して、読み込み直しても消えないようにします。

この章の完成見本：`steps/18-fetch-storage/`

## 1. JSON ファイルを見てみる

### やること

`work/data/books.json` を開いて、中身を見てみます。このファイルは、教材に最初から入っています。

```json title="work/data/books.json"
[
  {
    "id": 1,
    "title": "吾輩は猫である",
    "author": "夏目漱石",
    "status": "done",
    "rating": 4,
    "finished": "2026-01-12",
    "memo": "猫の目から見た人間たちが、まじめなのにどこかおかしい。"
  },
  ...
]
```

### なにが起きたか

第17章で `app.js` に書いた配列と、ほとんど同じ形です。これは JSON（ジェイソン、JavaScript Object Notation）という書き方で、JavaScript のオブジェクトや配列の書き方をもとにした、データをやりとりするための形式です。

JavaScript の書き方とのちがいは、次のとおりです。

- 名前（`"title"` など）も、必ず `"`（ダブルクォーテーション）で囲む
- 文字列も、必ず `"` で囲む（`'` は使えない）
- 最後の項目のあとに `,` をつけてはいけない
- コメントは書けない

JSON は、Web のサービスどうしがデータをやりとりするときに、最もよく使われる形式です。天気予報や地図などのサービスが提供している API（プログラムから使うための窓口）も、多くは JSON でデータを返します。

## 2. fetch でデータを読み込む

### やること

1. `app.js` の最初にある `const books = [ ... ];` の部分を、すべて消して、次の1行に書き換えます

```js title="work/app.js"
// --- 本のデータ ---
// データはファイル（data/books.json）から読み込む。読み込みが終わるまでは空っぽ。
let books = [];
```

2. `app.js` の最後にある `renderBooks();` の1行を消して、代わりに次の内容を書きます

```js title="work/app.js"
// --- データの読み込み ---
async function loadBooks() {
  // fetch でファイルを取りに行き、届くまで await で待つ
  const response = await fetch("data/books.json");
  if (!response.ok) {
    throw new Error(`データを読み込めませんでした（${response.status}）`);
  }
  return await response.json(); // JSON の文字 → 配列に変換
}

// --- ページを開いたときの流れ ---
async function init() {
  bookList.innerHTML = '<p class="list-message">読み込み中…</p>';
  try {
    books = await loadBooks();
    renderBooks();
  } catch (error) {
    bookList.innerHTML = `<p class="list-message is-error">${escapeHTML(error.message)}</p>`;
  }
}

init();
```

3. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 読み込み中・エラーの表示 --- */
.list-message {
  grid-column: 1 / -1;
  padding: 24px;
  text-align: center;
  color: var(--color-muted);
  background-color: var(--color-surface);
  border: 1px dashed var(--color-border);
  border-radius: var(--radius);
}

.list-message.is-error {
  color: var(--color-accent);
  border-color: var(--color-accent);
}
```

### 結果

これまでと同じように、5冊の本が表示されます。見た目は第17章と変わりませんが、データは `books.json` から読み込まれています。

`books.json` の「走れメロス」の `"rating": 0` を `"rating": 2` に、`"status": "want"` を `"status": "done"` に書き換えて保存し、ページを読み込み直してみてください。「走れメロス」が読んだ本になり、★が2つになります。確かめたら、元に戻しておきましょう。

### うまくいかないとき

試しに、`fetch("data/books.json")` を `fetch("data/book.json")`（`s` を消す）に書き換えて、読み込み直してみてください。一覧に、赤い文字で「データを読み込めませんでした（404）」と表示されます。404 は「ファイルが見つからない」という意味の番号です。確かめたら、元に戻しておきましょう。

### なにが起きたか

#### fetch

`fetch("data/books.json")` は、サーバーに「`data/books.json` をください」とお願いする関数です。第2章で、わざわざサーバーを使う理由として「ファイルの読み込みが、ダブルクリックで開いたページでは使えない」と説明しました。それが、この `fetch` です。

`fetch` は、インターネットの向こうにある別のサービスにも使えます。教材の `examples/fetch-api.html` では、郵便番号から住所を調べるサービス（API）に `fetch` でお願いして、結果を表示しています。

ファイルやデータが届くまでには、時間がかかります。第15章で説明したとおり、JavaScript は待っている間にほかの仕事を止めないよう、「届いたら教えて」と予約する形をとります。

#### async と await

`await` は、「この処理の結果が届くまで、この関数の続きを待つ」という意味です。`await` を使うと、届いたあとの処理を、ふつうの順番で上から下へ書けます。

```js
const response = await fetch("data/books.json"); // 1. ファイルが届くまで待つ
const books = await response.json(); // 2. 中身を JSON として読み終わるまで待つ
```

`await` は、`async` をつけた関数の中でだけ使えます。`async` をつけた関数は、結果を「あとで届く値」として返すので、呼ぶ側でも `await` で受け取ります（`init` の中の `books = await loadBooks();`）。

`await` で待っているのは、その関数の中だけです。ページ全体が止まるわけではないので、待っている間もボタンを押したり、スクロールしたりできます。

#### response

`fetch` の結果（`response`）には、サーバーからの返事の情報が入っています。

| 書き方 | 意味 |
|---|---|
| `response.ok` | うまくいったか（`true` / `false`） |
| `response.status` | 結果の番号。200 は成功、404 は見つからない、500 はサーバーの不具合 |
| `response.json()` | 中身を JSON として読み、オブジェクトや配列にする |

#### エラーを受け止める

`throw new Error("...")` は、「ここでエラーが起きた」と知らせる書き方です。

`try { ... } catch (error) { ... }` で囲むと、`try` の中でエラーが起きたとき、プログラムを止めずに `catch` の中の処理へ移ります。ここでは、エラーのメッセージを一覧の場所に表示しています。

データの読み込みは、ネットワークが切れていたり、ファイルの場所をまちがえたりと、失敗することがあります。失敗したときに何も表示されないと、利用者は何が起きたかわかりません。「読み込み中」「失敗した」をきちんと表示するのは、データを読み込むアプリの大事な仕事です。

## 3. ブラウザに保存する

`books.json` は、サーバーにあるファイルです。ブラウザの JavaScript からは、読むことはできても、書き換えることはできません。そこで、追加した本は、ブラウザの中に保存します。

### やること

1. `app.js` の「データの読み込み」の部分を、次のように書き換えます

```js title="work/app.js"
// --- データの読み込みと保存 ---
const STORAGE_KEY = "hondana-books"; // 保存するときの名前

// ブラウザに保存してあればそれを、なければファイルを読み込む
async function loadBooks() {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved !== null) {
    return JSON.parse(saved); // 文字 → 配列に戻す
  }

  // fetch でファイルを取りに行き、届くまで await で待つ
  const response = await fetch("data/books.json");
  if (!response.ok) {
    throw new Error(`データを読み込めませんでした（${response.status}）`);
  }
  return await response.json(); // JSON の文字 → 配列に変換
}

// 今の books をブラウザに保存する
function saveBooks() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(books)); // 配列 → 文字にして保存
}

// 「最初のデータに戻す」ボタン
document.querySelector("#reset-data").addEventListener("click", () => {
  if (confirm("追加した本を消して、最初のデータに戻しますか？")) {
    localStorage.removeItem(STORAGE_KEY);
    location.reload(); // ページを読み込み直す
  }
});
```

2. `submit` の処理の中で、データを変えたあとに保存するようにします

```js title="work/app.js"
  books.push(book); // 1. データを変える
  saveBooks(); // 2. データを保存する
  renderBooks(); // 3. データから画面を作り直す
```

3. `index.html` の「このページについて」に、「最初のデータに戻す」ボタンを書き足します

```html title="work/index.html"
      <p>本のデータは、著作権の切れた<strong>青空文庫</strong>の作品を例に使っています。</p>
      <p>追加した本は、このブラウザの中に保存されます。</p>
      <p><button type="button" class="button-small" id="reset-data">最初のデータに戻す</button></p>
```

### 結果

本を追加してから、ページを読み込み直してみてください。追加した本が消えずに残っています。ブラウザを閉じて開き直しても残っています。

「最初のデータに戻す」を押すと、追加した本が消え、最初の5冊に戻ります。

保存されたデータは、開発者ツールで見られます。Chrome や Edge では「Application」（アプリケーション）タブ、Firefox では「ストレージ」タブを開き、「Local Storage」の中の `http://localhost:8080` を選ぶと、`hondana-books` という名前で、本のデータが文字として保存されているのがわかります。

### なにが起きたか

#### localStorage

`localStorage` は、ブラウザの中に、文字のデータを保存しておける場所です。

| 書き方 | 意味 |
|---|---|
| `localStorage.setItem("名前", "文字")` | 名前をつけて保存する |
| `localStorage.getItem("名前")` | 名前で読み出す。なければ `null` |
| `localStorage.removeItem("名前")` | 消す |

保存したデータは、同じブラウザで同じサイトを開いたときだけ読めます。別のブラウザや、別のパソコンからは見えません。また、ブラウザの閲覧履歴を消すと、一緒に消えることがあります。

ほかの人と共有したり、どのパソコンからでも見られるようにしたりするには、データをサーバーに保存する仕組み（バックエンド）が必要です。それはこの本の範囲を超えるので、ここではブラウザへの保存にとどめます。

#### JSON.stringify と JSON.parse

`localStorage` には、文字しか保存できません。そこで、配列を JSON の文字に変換してから保存し、読み出したら配列に戻しています。

| 書き方 | 変換 |
|---|---|
| `JSON.stringify(配列やオブジェクト)` | 配列やオブジェクト → JSON の文字 |
| `JSON.parse(JSON の文字)` | JSON の文字 → 配列やオブジェクト |

#### 読み込みの順番

`loadBooks` は、次の順番でデータを探します。

1. ブラウザに保存してあれば、それを使う
2. なければ、`books.json` を読み込む（初めて開いたとき）

「最初のデータに戻す」で保存したデータを消すと、次に開いたときは2に戻ります。

#### データが中心になった

この章で、「ほんだな」のデータの流れは次のようになりました。

```
books.json / localStorage ──（読み込む）──▶ books（配列）──（renderBooks）──▶ 画面
                ▲                               │
                └──────（saveBooks で保存）─────┘
```

本の情報は、いつも `books` という配列にあります。画面は、その配列から作られた「結果」にすぎません。だから、保存するときも画面を調べる必要はなく、`books` をそのまま保存すれば済みます。

もし第11章〜第14章の作り方のままだったら、本の情報は画面の要素の中にしかないので、保存するためには、カードの要素を1枚ずつ調べて、タイトルや著者を読み取らなければならなかったでしょう。

## この章のまとめ

- JSON は、データをやりとりするための形式です
- `fetch` でファイルや API からデータを取得し、`await` で届くのを待ちます
- 読み込みは失敗することがあるので、`try` / `catch` で受け止めて、利用者に知らせます
- `localStorage` に保存すると、読み込み直してもデータが残ります
- データを中心に作ると、保存も「データをそのまま保存する」だけで済みます

次の章では、どんどん長くなってきた `app.js` を、役割ごとに部品に分けていきます。
