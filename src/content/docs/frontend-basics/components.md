---
title: "第19章 作品づくり：関数で部品を作る"
sidebar:
  order: 19
---

第17章の `renderBooks` の中には、カード1枚分の長い HTML が書かれていました。この章では、画面を「部品」に分け、それぞれを関数にします。さらに、長くなった `app.js` を、役割ごとのファイルに分けます。

この章で作る「データを受け取って、画面の一部を返す関数」は、React のコンポーネントとほとんど同じ考え方です。

この章の完成見本：`steps/19-components/`

## 1. 部品とは何か

「ほんだな」のカードを見ると、いくつかの部品が組み合わさってできていることがわかります。

```
BookList（本の一覧）
└── BookCard（本1冊分のカード） × 冊数
    ├── Badge（「読んだ」「読みたい」のラベル）
    ├── Stars（★の数）
    └── Memo（開け閉めできるメモ）
```

それぞれの部品を、「データを受け取って、HTML の文字を返す関数」にします。

```js
function Stars({ rating }) {
  return `<span class="stars">${"★".repeat(rating)}${"☆".repeat(5 - rating)}</span>`;
}

Stars({ rating: 3 }); // '<span class="stars">★★★☆☆</span>'
```

この関数のことを「コンポーネント」と呼びます。

ふつうの関数とちがって名前を大文字で始めているのは、「これは画面の部品を返す関数です」という目印です。React でも、コンポーネントの名前は大文字で始める決まりになっています。

引数を `{ rating }` という形（第16章の分割代入）で受け取っているのは、部品に渡すデータが増えても、名前で区別できるようにするためです。部品に渡すデータのことを、React では「props（プロップス）」と呼びます。

## 2. ファイルを分ける準備

### やること

1. `work` フォルダの中に `js` フォルダを作ります
2. `ui.js` を `js` フォルダの中に移動します
3. `js` フォルダの中に、空のファイルを4つ作ります
   - `utils.js`（いろいろな場所で使う小さな道具）
   - `storage.js`（データの読み込みと保存）
   - `components.js`（画面の部品）
   - `main.js`（プログラムの入り口）
4. `index.html` の `<head>` の2つの `<script>` を、次の1行に書き換えます

```html title="work/index.html"
  <script type="module" src="js/main.js"></script>
```

`app.js` は、このあと中身を各ファイルに移してから消します。

### なにが起きたか

`type="module"` をつけて読み込んだ JavaScript は「モジュール」として扱われます（第16章）。モジュールは、`import` を使ってほかのファイルを読み込めます。`main.js` から読み込みが始まり、必要なファイルが芋づる式に読み込まれます。

`type="module"` のスクリプトは、`defer` と同じく、HTML を最後まで読み終えてから実行されます。

## 3. 道具とデータの読み書きを分ける

### やること

1. `js/utils.js` に、`escapeHTML` と `sortBooks` を移します。それぞれの `function` の前に `export` をつけます

```js title="work/js/utils.js"
// いろいろな場所で使う、小さな道具

// 文字を HTML に埋め込んでも安全な形に変える
export function escapeHTML(text) {
  return String(text)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

// 並び順に合わせて、配列を並べ替えたコピーを作る
export function sortBooks(list, sortType) {
  const copied = [...list];
  if (sortType === "title") {
    copied.sort((a, b) => a.title.localeCompare(b.title, "ja"));
  } else if (sortType === "rating") {
    copied.sort((a, b) => b.rating - a.rating);
  } else {
    copied.sort((a, b) => b.id - a.id);
  }
  return copied;
}
```

2. `js/storage.js` に、データの読み込みと保存を移します。`saveBooks` は、保存する配列を引数で受け取るように変えます

```js title="work/js/storage.js"
// データの読み込みと保存

const STORAGE_KEY = "hondana-books";

// ブラウザに保存してあればそれを、なければファイルを読み込む
export async function loadBooks() {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved !== null) {
    return JSON.parse(saved);
  }
  const response = await fetch("data/books.json");
  if (!response.ok) {
    throw new Error(`データを読み込めませんでした（${response.status}）`);
  }
  return await response.json();
}

// 受け取った配列をブラウザに保存する
export function saveBooks(books) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(books));
}

// 保存したデータを消す
export function clearBooks() {
  localStorage.removeItem(STORAGE_KEY);
}
```

3. `js/ui.js` の `function showToast(message) {` の前に `export` をつけます

```js title="work/js/ui.js"
export function showToast(message) {
```

### なにが起きたか

`export` をつけた関数だけが、ほかのファイルから `import` で使えます。`export` をつけていない変数や関数は、そのファイルの中だけで使えます。

これまでは、すべての変数や関数が1つの大きな場所（グローバル）にあり、どのファイルからでも使えました。便利な反面、別のファイルで同じ名前を使うとぶつかってしまいます。モジュールにすると、ファイルごとに名前が分かれ、外に見せるものだけを `export` で選べます。

`saveBooks` を「引数で配列を受け取る」形に変えたのは、`storage.js` が `books` という変数のありかを知らなくても済むようにするためです。関数が外の変数に頼らず、必要なものを引数でもらうようにすると、ファイルを分けやすくなります。

## 4. 画面の部品を作る

### やること

`js/components.js` に、次の内容を書きます。

```js title="work/js/components.js"
// 画面の部品（コンポーネント）
// どれも「データを受け取って、HTML の文字を返す関数」

import { escapeHTML } from "./utils.js";

// 星の数を表示する部品
export function Stars({ rating }) {
  return `<span class="stars" aria-label="5段階中${rating}">${"★".repeat(rating)}${"☆".repeat(5 - rating)}</span>`;
}

// 状態のラベル
export function Badge({ status }) {
  return `<span class="badge">${status === "done" ? "読んだ" : "読みたい"}</span>`;
}

// メモ（開け閉めできる部分）
export function Memo({ text }) {
  return `
    <details class="book-memo">
      <summary>メモを見る</summary>
      <p>${escapeHTML(text)}</p>
    </details>
  `;
}

// 本1冊分のカード
export function BookCard({ book }) {
  const isDone = book.status === "done";
  return `
    <article class="book ${isDone ? "is-done" : ""}">
      <img class="book-icon" src="images/${isDone ? "book-open" : "book-closed"}.svg" alt="" width="40" height="40">
      <h3 class="book-title">${escapeHTML(book.title)}</h3>
      <p class="book-author">${escapeHTML(book.author || "著者不明")}</p>
      <p class="book-meta">
        ${Badge({ status: book.status })}
        ${isDone ? Stars({ rating: book.rating }) : ""}
        ${book.finished ? `<span class="finished">${escapeHTML(book.finished)} 読了</span>` : ""}
      </p>
      ${book.memo ? Memo({ text: book.memo }) : ""}
    </article>
  `;
}

// 本の一覧（BookCard を並べるだけ）
export function BookList({ books }) {
  return books.map((book) => BookCard({ book })).join("");
}
```

### なにが起きたか

`BookCard` の中で、`Badge`、`Stars`、`Memo` を呼んでいます。`BookList` の中では、`BookCard` を本の数だけ呼んでいます。小さな部品を組み合わせて、大きな部品を作っているのです。

```
BookList({ books })
  └─ books.map((book) => BookCard({ book }))
        ├─ Badge({ status: book.status })
        ├─ Stars({ rating: book.rating })   ← 読んだ本のときだけ
        └─ Memo({ text: book.memo })        ← メモがあるときだけ
```

部品に分けると、次のような良いことがあります。

- `BookCard` を読むと、カードの構造がひと目でわかる。★の作り方などの細かいことは、それぞれの部品の中に隠れている
- ★の表示を変えたいときは、`Stars` だけを直せばよい
- `Stars` は、ほかの場所（たとえば、評価の平均を表示する場所）でも使い回せる

`escapeHTML` は、部品の中で、文字を HTML に埋め込むところで使っています。部品を使う側は、文字を安全にすることを気にしなくても済みます。

## 5. 入り口のファイルを作る

### やること

`js/main.js` に、`app.js` の残りの部分を移します。最初に、使うものを `import` します。

```js title="work/js/main.js"
// ここがプログラムの入り口。部品や道具は、ほかのファイルから import する。

import { showToast } from "./ui.js";
import { escapeHTML, sortBooks } from "./utils.js";
import { loadBooks, saveBooks, clearBooks } from "./storage.js";
import { BookList } from "./components.js";

let books = [];

// --- 画面を作る ---
const bookList = document.querySelector("#book-list");
const sortSelect = document.querySelector("#sort");

function renderBooks() {
  bookList.innerHTML = BookList({ books: sortBooks(books, sortSelect.value) });
}

sortSelect.addEventListener("change", () => {
  renderBooks();
});
```

そのあとに、`app.js` のメモの文字数、タイトルのチェック、本の追加、「最初のデータに戻す」、`init` の処理を続けて移します。変えるのは、次の3か所です。

```js title="work/js/main.js"
  // 本の追加：saveBooks に books を渡す
  books.push(book);
  saveBooks(books);
  renderBooks();
```

```js title="work/js/main.js"
// 最初のデータに戻す：clearBooks を使う
document.querySelector("#reset-data").addEventListener("click", () => {
  if (confirm("追加した本を消して、最初のデータに戻しますか？")) {
    clearBooks();
    location.reload();
  }
});
```

```js title="work/js/main.js"
// ページを開いたときの流れ（中身は第18章と同じ）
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

すべて移し終わったら、`app.js` を消します。`main.js` 全体は、完成見本 `steps/19-components/js/main.js` で確認できます。

### 結果

見た目と動きは、第18章とまったく同じです。読み込み、並び替え、追加、保存、ダークモード、タイマーが、すべてこれまでどおり動きます。

うまく動かないときは、開発者ツールの「Console」タブを見てください。`import` で指定したファイル名や、`export` のつけ忘れがあると、次のようなエラーが出ます。

```
Uncaught SyntaxError: The requested module './utils.js' does not provide an export named 'sortBooks'
```

これは「`utils.js` に、`sortBooks` という名前の `export` がない」という意味です。

### なにが起きたか

`renderBooks` の中身は、たった1行になりました。

```js
bookList.innerHTML = BookList({ books: sortBooks(books, sortSelect.value) });
```

「並べ替えた本の一覧を、`BookList` 部品にして、`bookList` に入れる」と、やりたいことをそのまま読める形になっています。

ファイルの役割は、次のように分かれました。

| ファイル | 役割 |
|---|---|
| `main.js` | 入り口。データを持ち、イベントを受け取り、画面を作る |
| `components.js` | 画面の部品。データを受け取って HTML を返すだけ |
| `storage.js` | データの読み込みと保存 |
| `utils.js` | いろいろな場所で使う道具 |
| `ui.js` | ダークモード・お知らせ・タイマー |

`components.js` の部品は、どれも「受け取ったデータから HTML を作って返す」だけで、ページの要素を探したり、書き換えたりはしません。同じデータを渡せば、いつも同じ HTML が返ってきます。このように、部品を「データから見た目を作るだけのもの」にしておくと、部品の動きが予想しやすくなり、テストもしやすくなります。

## この章のまとめ

- 画面を部品に分け、「データ（props）を受け取って HTML を返す関数」にしました。これがコンポーネントの考え方です
- 小さな部品を組み合わせて、大きな部品を作れます
- `export` と `import` で、プログラムを役割ごとのファイルに分けられます
- `type="module"` をつけると、JavaScript をモジュールとして読み込めます

次の章では、第17章で外した「読んだ！」と「削除」のボタンを、新しい作り方で復活させます。
