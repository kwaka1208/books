---
title: "第17章 作品づくり：配列からリストを作る"
sidebar:
  order: 17
---

この章から、「ほんだな」の作り方を変えます。これまでは、本のカードを HTML に直接書き、JavaScript でそれを書き換えてきました。これからは、本の情報を JavaScript の「データ」として持ち、そのデータから画面を作ります。

この章の完成見本：`steps/17-array-render/`

## この章でやること

```
これまで：HTML に書いたカード ──（JavaScript で書き換える）──▶ 画面

これから：本のデータ（配列） ──（JavaScript で HTML を作る）──▶ 画面
```

本の追加は、「カードの要素を作って入れる」のではなく、「データに1冊足して、画面を作り直す」という手順に変わります。

:::note
この章では、作り方を切り替えるために、カードの「読んだ！」「削除」ボタンをいったん外します。第20章で、新しい作り方に合わせて作り直します。
:::

## 1. ファイルを分ける

ダークモード、お知らせ、読書タイマーは、これまでどおりの作り方で十分に動いています。これらは `ui.js` というファイルに分け、本棚の部分だけを新しく作り直します。

### やること

1. `work` フォルダの `script.js` のファイル名を `ui.js` に変えます（VS Code のファイル一覧で右クリックして「名前の変更」）
2. `ui.js` の中から、次の3つ以外の部分を消します
   - ダークモードの切り替え
   - 数秒で消えるお知らせ（`showToast`）
   - 読書タイマー

   残すコードは、完成見本 `steps/17-array-render/ui.js` と同じです。
3. `work` フォルダに、新しいファイル `app.js` を作ります（中身は次の手順で書きます）
4. `index.html` の `<head>` の `<script>` を、次の2行に書き換えます

```html title="work/index.html"
  <script src="ui.js" defer></script>
  <script src="app.js" defer></script>
```

### なにが起きたか

`defer` をつけたスクリプトは、書いた順番に実行されます。`ui.js` で作った `showToast` 関数は、あとから実行される `app.js` の中でも使えます。

## 2. HTML のカードを消す

### やること

`index.html` の「本の一覧」の部分を、次のように書き換えます。HTML に書いていた3冊のカードは、すべて消します。

```html title="work/index.html"
    <section id="list" class="section">
      <h2 class="section-title">本の一覧</h2>
      <div class="list-controls">
        <label><input type="checkbox" id="only-want"> 読みたい本だけ表示する</label>
        <label>
          並び順
          <select id="sort">
            <option value="new">追加した順</option>
            <option value="title">タイトル順</option>
            <option value="rating">評価の高い順</option>
          </select>
        </label>
      </div>
      <div class="book-list" id="book-list">
        <!-- ここに JavaScript で本のカードを並べる -->
      </div>
    </section>
```

`style.css` の最後には、次の内容を書き足します。

```css title="work/style.css"
/* --- 一覧の操作パネル --- */
.list-controls {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px 16px;
  margin-bottom: 16px;
}

select {
  padding: 4px 8px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  font: inherit;
  background-color: var(--color-surface);
  color: var(--color-text);
}

.finished {
  display: block;
  font-size: 0.8rem;
  color: var(--color-muted);
}
```

### 結果

本の一覧が空っぽになり、「読みたい本だけ表示する」の右に「並び順」の選択肢が表示されます。

## 3. データを用意して、画面を作る

### やること

`app.js` に、次の内容を書きます。

```js title="work/app.js"
// --- 本のデータ（配列の中に、1冊ずつオブジェクトが入っている） ---
const books = [
  {
    id: 1,
    title: "吾輩は猫である",
    author: "夏目漱石",
    status: "done",
    rating: 4,
    finished: "2026-01-12",
    memo: "猫の目から見た人間たちが、まじめなのにどこかおかしい。",
  },
  {
    id: 2,
    title: "銀河鉄道の夜",
    author: "宮沢賢治",
    status: "done",
    rating: 5,
    finished: "2026-02-03",
    memo: "夜空を走る列車の場面が、とにかくきれい。",
  },
  {
    id: 3,
    title: "走れメロス",
    author: "太宰治",
    status: "want",
    rating: 0,
    finished: "",
    memo: "",
  },
  {
    id: 4,
    title: "羅生門",
    author: "芥川龍之介",
    status: "want",
    rating: 0,
    finished: "",
    memo: "",
  },
  {
    id: 5,
    title: "注文の多い料理店",
    author: "宮沢賢治",
    status: "done",
    rating: 3,
    finished: "2026-03-20",
    memo: "店の「注文」が、だんだんあやしくなっていくのがこわい。",
  },
];

// --- 文字を HTML に埋め込んでも安全な形に変える ---
// 例：「<b>」という文字を、タグではなくただの文字として表示させる
function escapeHTML(text) {
  return String(text)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

// --- 配列の中身を、HTML にして画面に並べる ---
const bookList = document.querySelector("#book-list");

function renderBooks() {
  // map で「1冊のデータ」を「1枚のカードの HTML」に変換し、join でつなげる
  const html = books
    .map((book) => {
      const isDone = book.status === "done";
      return `
        <article class="book ${isDone ? "is-done" : ""}">
          <img class="book-icon" src="images/${isDone ? "book-open" : "book-closed"}.svg" alt="" width="40" height="40">
          <h3 class="book-title">${escapeHTML(book.title)}</h3>
          <p class="book-author">${escapeHTML(book.author || "著者不明")}</p>
          <p class="book-meta">
            <span class="badge">${isDone ? "読んだ" : "読みたい"}</span>
            ${isDone ? `<span class="stars">${"★".repeat(book.rating)}${"☆".repeat(5 - book.rating)}</span>` : ""}
            ${book.finished ? `<span class="finished">${escapeHTML(book.finished)} 読了</span>` : ""}
          </p>
          ${
            book.memo
              ? `<details class="book-memo">
                  <summary>メモを見る</summary>
                  <p>${escapeHTML(book.memo)}</p>
                </details>`
              : ""
          }
        </article>
      `;
    })
    .join("");

  bookList.innerHTML = html;
}

// 最初に1回、画面を作る
renderBooks();
```

### 結果

本の一覧に、5冊のカードが表示されます。HTML には1冊も書いていないのに、これまでと同じ見た目のカードが並びます。「羅生門」と「注文の多い料理店」が増え、読み終えた日も表示されるようになりました。

「読みたい本だけ表示する」にチェックを入れると、第8章と同じように、読んだ本が消えます。カードの HTML を JavaScript で作っても、クラスが同じなら CSS はそのまま働きます。

### なにが起きたか

#### データの形

`books` は、本1冊分のオブジェクトが入った配列です。1冊のオブジェクトは、次のような情報を持っています。

| 名前 | 中身 | 例 |
|---|---|---|
| `id` | 本ごとにちがう番号 | `1` |
| `title` | タイトル | `"吾輩は猫である"` |
| `author` | 著者 | `"夏目漱石"` |
| `status` | 状態。`"done"`（読んだ）か `"want"`（読みたい） | `"done"` |
| `rating` | 評価（0〜5） | `4` |
| `finished` | 読み終えた日 | `"2026-01-12"` |
| `memo` | メモ | `"猫の目から..."` |

画面に出す「読んだ」「★★★★☆」のような文字は、データには入れていません。データには `status: "done"` や `rating: 4` のような元の情報だけを入れ、表示用の文字は画面を作るときに組み立てます。

#### map で、データを HTML に変換する

`renderBooks` の中心は、`books.map(...)` です。

```
books（データの配列）            map のあと（HTML の文字の配列）
┌─────────────────────┐          ┌──────────────────────────────┐
│ { title: "吾輩は…" } │ ──────▶ │ "<article>…吾輩は…</article>" │
│ { title: "銀河…" }   │ ──────▶ │ "<article>…銀河…</article>"   │
│ { title: "走れ…" }   │ ──────▶ │ "<article>…走れ…</article>"   │
└─────────────────────┘          └──────────────────────────────┘
                                                │ join("")
                                                ▼
                                   1つの長い HTML の文字
```

`map` に渡した関数は、1冊分のデータ（`book`）を受け取って、1枚分のカードの HTML を返します。`map` は、それを全部の本について行い、HTML の文字の配列を作ります。最後に `join("")` で、配列を1つの文字列につなげます。

HTML の組み立てには、テンプレートリテラル（第16章）を使っています。`${ }` の中では、三項演算子で条件によって中身を変えています。たとえば `${isDone ? "読んだ" : "読みたい"}` は、読んだ本なら「読んだ」、そうでなければ「読みたい」になります。何も表示しないときは、空の文字列 `""` にします。

#### innerHTML で、まとめて書き換える

`bookList.innerHTML = html;` は、`bookList` の中身を、`html` に入っている HTML で丸ごと置きかえます。

| 書き方 | 入れた文字の扱い |
|---|---|
| `textContent` | ただの文字として表示する（第12章） |
| `innerHTML` | HTML として解釈し、要素を作る |

第13章では、`createElement` で要素を1つずつ作って組み立てました。`innerHTML` を使うと、HTML の見た目に近い形で、まとめて書けます。

#### escapeHTML が必要な理由

`innerHTML` は、入れた文字を HTML として解釈します。もし本のタイトルに `<img src=x onerror="alert('乗っ取り')">` のような文字が入っていたら、それがそのまま要素として作られ、中に仕込まれたプログラムが実行されてしまいます。

これは「クロスサイトスクリプティング（XSS）」と呼ばれる、Web で最もよく知られた攻撃の1つです。利用者が入力した文字を、そのまま HTML として扱うと起こります。

`escapeHTML` は、第5章で見た「特別な文字」の書き方を使って、`<` を `&lt;` に、`>` を `&gt;` に置きかえます。こうすると、ブラウザはそれをタグではなく、ただの文字として表示します。

**利用者が入力した文字や、外から読み込んだ文字を `innerHTML` に入れるときは、必ず `escapeHTML` を通します。** タイトル、著者、メモ、読み終えた日には、すべて `escapeHTML` を使っています。

## 4. 並び替える

### やること

`app.js` の `escapeHTML` の下に、並べ替えの関数を書き足し、`renderBooks` の最初の部分を書き換えます。

```js title="work/app.js"
// --- 並び順に合わせて、配列を並べ替えたコピーを作る ---
function sortBooks(list, sortType) {
  const copied = [...list]; // 元の配列を変えないように、コピーしてから並べ替える
  if (sortType === "title") {
    copied.sort((a, b) => a.title.localeCompare(b.title, "ja"));
  } else if (sortType === "rating") {
    copied.sort((a, b) => b.rating - a.rating);
  } else {
    copied.sort((a, b) => b.id - a.id); // id が大きい＝あとから追加した本
  }
  return copied;
}

// --- 配列の中身を、HTML にして画面に並べる ---
const bookList = document.querySelector("#book-list");
const sortSelect = document.querySelector("#sort");

function renderBooks() {
  const sorted = sortBooks(books, sortSelect.value);

  // map で「1冊のデータ」を「1枚のカードの HTML」に変換し、join でつなげる
  const html = sorted
    .map((book) => {
      // ...（ここから下は同じ）
```

`renderBooks();` の上に、並び順が変わったときの処理を書き足します。

```js title="work/app.js"
// 並び順が変わったら、描き直す
sortSelect.addEventListener("change", () => {
  renderBooks();
});

// 最初に1回、画面を作る
renderBooks();
```

### 結果

「並び順」で「タイトル順」を選ぶと、本がタイトルの五十音順に並びかわります。「評価の高い順」を選ぶと、★の多い順になります。「追加した順」は、新しく追加した本が先頭です。

### なにが起きたか

`sort` は、配列を並べ替えるメソッドです。並べ方は、2つの要素 `a` と `b` を受け取って、どちらを先にするかを数で返す関数で決めます。

| 関数が返す数 | 意味 |
|---|---|
| マイナス | `a` を先にする |
| プラス | `b` を先にする |
| 0 | そのまま |

`b.rating - a.rating` は、`b` のほうが評価が高ければプラスになるので、評価の高い順に並びます。`localeCompare` は、文字列を辞書の順番で比べるメソッドです。

`sort` は元の配列を直接並べ替えてしまうので、`[...list]` でコピーしてから並べ替えています（第16章）。元の `books` の順番は、いつも変わりません。

ここで大事なのは、並び替えのために画面を直接いじっていないことです。カードの要素を1枚ずつ動かすのではなく、データを並べ替えて、画面を作り直しています。

## 5. 本を追加する

### やること

`app.js` の `renderBooks();` の上に、フォームの処理を書き足します。第12章・第13章で書いた処理とほぼ同じですが、最後の部分が変わります。

```js title="work/app.js"
// --- メモの文字数（第12章） ---
const memoInput = document.querySelector("#memo");
const memoCount = document.querySelector("#memo-count");

memoInput.addEventListener("input", () => {
  const length = memoInput.value.length;
  memoCount.textContent = `${length} / 200`;
  memoCount.classList.toggle("is-over", length > 180);
});

// --- タイトルが空なら追加できない（第13章） ---
const titleInput = document.querySelector("#title");
const submitButton = document.querySelector("#submit-button");

titleInput.addEventListener("input", () => {
  submitButton.disabled = titleInput.value.trim() === "";
});

// --- 本を追加する：配列にデータを足して、描き直す ---
const form = document.querySelector("#book-form");
const formMessage = document.querySelector("#form-message");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const book = {
    id: Date.now(), // 今の時刻（ミリ秒）を、かぶらない番号として使う
    title: titleInput.value.trim(),
    author: document.querySelector("#author").value.trim(),
    status: form.elements.status.value,
    rating: Number(document.querySelector("#rating").value),
    finished: document.querySelector("#finished").value,
    memo: memoInput.value.trim(),
  };

  books.push(book); // 1. データを変える
  renderBooks(); // 2. データから画面を作り直す

  formMessage.textContent = `「${book.title}」を追加しました。`;
  showToast(`「${book.title}」を追加しました`); // ui.js で作った関数
  form.reset();
});

form.addEventListener("reset", () => {
  memoCount.textContent = "0 / 200";
  memoCount.classList.remove("is-over");
  submitButton.disabled = true;
});
```

### 結果

フォームから本を追加すると、一覧にカードが増えます。「並び順」をどれにしていても、その並び順の正しい位置に入ります。

タイトルに `<b>坊っちゃん</b>` と入れて追加してみてください。太字にはならず、`<b>坊っちゃん</b>` という文字のまま表示されます。`escapeHTML` が働いています。

### なにが起きたか

本を追加する処理は、たった2行になりました。

```js
books.push(book); // 1. データを変える
renderBooks(); // 2. データから画面を作り直す
```

第13章の `createBookCard` のように、要素を1つずつ作る必要はありません。カードの形は `renderBooks` の中の1か所にだけ書いてあり、最初に表示するときも、追加したときも、並び替えたときも、同じ形でカードが作られます。

`Date.now()` は、1970年1月1日から今までの時間をミリ秒で表した数です。押すたびに大きくなるので、かぶらない番号として使えます。

## この章のまとめ

- 本の情報を、オブジェクトの配列として JavaScript で持つようにしました
- `map` でデータを HTML に変換し、`join` でつなげ、`innerHTML` で画面に入れます
- 利用者の入力など、外から来た文字を `innerHTML` に入れるときは、必ず `escapeHTML` を通します
- 並び替えや追加では、画面を直接いじらず、データを変えてから画面を作り直します

ただし、まだ読み込み直すと、追加した本は消えてしまいます。次の章では、データをファイルから読み込み、ブラウザに保存できるようにします。
