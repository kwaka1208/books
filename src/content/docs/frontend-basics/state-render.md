---
title: "第20章 作品づくり：データと画面を同期させる"
sidebar:
  order: 20
---

この章では、「ほんだな」の作り方の仕上げとして、ひとつのルールを決めます。

> 画面を直接さわらない。データ（状態）を変えたら、画面はそこから作り直す。

このルールにしたがって、第17章で外した「読んだ！」と「削除」のボタンを復活させます。この章で作る仕組みは、React などのフレームワークの中心にある仕組みを、自分の手で小さく作ったものです。

この章の完成見本：`steps/20-state-render/`

## 1. 状態（state）を1か所にまとめる

画面を作るのに必要なデータを「状態（state、ステート）」と呼びます。「ほんだな」の一覧を作るのに必要なのは、次の2つです。

- 本の配列（`books`）
- 並び順（`sort`）

第19章までは、本の配列は `books` という変数に、並び順は `<select>` の中に、と別々の場所にありました。これを1つのオブジェクトにまとめます。

### やること

`js/main.js` の `let books = [];` と、「画面を作る」の部分を、次のように書き換えます。

```js title="work/js/main.js"
// --- 状態（state）：画面を作るのに必要なデータを、1か所にまとめる ---
let state = {
  books: [],
  sort: "new",
};

// --- state を変える唯一の入り口 ---
function setState(changes) {
  state = { ...state, ...changes }; // 今の state に、変更分を上書きした新しい state を作る
  render(); // state が変わったら、必ず描き直す
}

// --- state から画面を作る ---
const bookList = document.querySelector("#book-list");

function render() {
  bookList.innerHTML = BookList({ books: sortBooks(state.books, state.sort) });
}
```

並び順の処理も、`setState` を使う形に書き換えます。

```js title="work/js/main.js"
// --- 並び順 ---
document.querySelector("#sort").addEventListener("change", (event) => {
  setState({ sort: event.target.value });
});
```

### なにが起きたか

この仕組みは、次の3つでできています。

| 名前 | 役割 |
|---|---|
| `state` | 画面を作るのに必要なデータ。ここが「正しい情報」のありか |
| `setState(changes)` | state を変える唯一の方法。変えたら、必ず `render` を呼ぶ |
| `render()` | state から画面を作る。画面を書き換えるのは、ここだけ |

```
         イベント（クリック・入力など）
                   │
                   ▼
            setState({ ... })
                   │ state を新しくする
                   ▼
               render()
                   │ state から HTML を作って入れる
                   ▼
                 画面
```

並び順を変えると、`setState({ sort: "title" })` が呼ばれ、state の `sort` が変わり、`render` が画面を作り直します。並び順の処理は「state をこう変えて」と言うだけで、画面をどう書き換えるかは知りません。

`{ ...state, ...changes }` は、今の state の中身をすべて広げたあと、`changes` の中身で上書きした、新しいオブジェクトです（第16章のスプレッド構文）。`setState({ sort: "title" })` なら、`books` はそのままで、`sort` だけが `"title"` になります。

## 2. データを変える操作を作る

次に、本のデータを変える操作（追加・切り替え・削除）を、関数にまとめます。

### やること

`js/main.js` の `render` の下に、次の内容を書き足します。

```js title="work/js/main.js"
// --- 本のデータを変える操作（すべて「新しい配列」を作って setState する） ---
function updateBooks(newBooks) {
  setState({ books: newBooks });
  saveBooks(newBooks);
}

function addBook(book) {
  updateBooks([...state.books, book]);
}

function toggleBook(id) {
  updateBooks(
    state.books.map((book) =>
      book.id === id
        ? { ...book, status: book.status === "done" ? "want" : "done" }
        : book
    )
  );
}

function deleteBook(id) {
  updateBooks(state.books.filter((book) => book.id !== id));
}
```

本の追加の処理（`submit`）の中も、`addBook` を使う形に書き換えます。

```js title="work/js/main.js"
  addBook(book);

  formMessage.textContent = `「${book.title}」を追加しました。`;
  showToast(`「${book.title}」を追加しました`);
  form.reset();
```

`init` の中も、`setState` を使う形に書き換えます。

```js title="work/js/main.js"
async function init() {
  bookList.innerHTML = '<p class="list-message">読み込み中…</p>';
  try {
    const books = await loadBooks();
    setState({ books }); // { books: books } の省略形
  } catch (error) {
    bookList.innerHTML = `<p class="list-message is-error">${escapeHTML(error.message)}</p>`;
  }
}
```

### なにが起きたか

3つの操作は、どれも元の配列を変えずに、新しい配列を作っています（第16章）。

| 操作 | 書き方 | 意味 |
|---|---|---|
| 追加 | `[...state.books, book]` | 今の本をすべて並べ、最後に1冊足した、新しい配列 |
| 切り替え | `state.books.map(...)` | 指定した `id` の本だけ `status` を入れかえた、新しい配列 |
| 削除 | `state.books.filter(...)` | 指定した `id` 以外の本だけ残した、新しい配列 |

切り替えの `map` の中は、少し複雑です。分解してみましょう。

```js
state.books.map((book) =>
  book.id === id // この本が、切り替えたい本なら
    ? { ...book, status: book.status === "done" ? "want" : "done" } // status だけ入れかえたコピー
    : book // そうでなければ、そのまま
);
```

`map` で全部の本を順に見て、切り替えたい本だけ「`status` を入れかえた新しいオブジェクト」にし、ほかの本はそのまま返します。

`{ books }` は、`{ books: books }` の省略形です。名前と変数名が同じときは、このように短く書けます。

`updateBooks` の中で、state を変えることと、保存することをまとめて行っています。データを変える操作は、すべてここを通るので、保存し忘れることがありません。

## 3. カードにボタンを戻す

### やること

1. `js/components.js` の `BookCard` の最後（`</article>` の直前）に、ボタンを書き足します

```js title="work/js/components.js"
      ${book.memo ? Memo({ text: book.memo }) : ""}
      <p class="book-actions">
        <button type="button" class="button-small" data-action="toggle" data-id="${book.id}" aria-pressed="${isDone}">
          ${isDone ? "読みたいに戻す" : "読んだ！"}
        </button>
        <button type="button" class="button-small" data-action="delete" data-id="${book.id}">削除</button>
      </p>
    </article>
```

2. `js/main.js` の「本のデータを変える操作」の下に、次の内容を書き足します

```js title="work/js/main.js"
// --- カードのボタン：一覧全体で1つだけクリックを待つ（イベントの委任） ---
bookList.addEventListener("click", (event) => {
  // クリックされた場所から、data-action を持つボタンを探す
  const button = event.target.closest("[data-action]");
  if (button === null) {
    return; // ボタン以外がクリックされたときは何もしない
  }

  const id = Number(button.dataset.id); // data-id="..." の値
  const book = state.books.find((item) => item.id === id);

  if (button.dataset.action === "toggle") {
    toggleBook(id);
  } else if (button.dataset.action === "delete") {
    if (confirm(`「${book.title}」を削除しますか？`)) {
      deleteBook(id);
      showToast(`「${book.title}」を削除しました`);
    }
  }
});
```

### 結果

カードに「読んだ！」と「削除」のボタンが戻ります。

- 「読んだ！」を押すと、ラベル・ボタンの文字・アイコン・★の表示が、すべてそろって切り替わります
- 「削除」を押すと、確認のあとにカードが消えます
- 新しく追加した本のボタンも、同じように動きます
- 並び順を「評価の高い順」にしてから「読んだ！」を押すと、カードが並び順の正しい位置へ移動します
- 読み込み直しても、切り替えや削除の結果が残っています

### なにが起きたか

#### 書き換える場所を考えなくてよくなった

第13章の `updateCard` では、「読んだ」に切り替えたときに、ラベル・ボタン・アイコンを一つひとつ書き換えていました。★の表示は書き換え忘れていたので、第13章の作品では、読みたい本を「読んだ」にしても★は出ませんでした。

今回の `toggleBook` は、データの `status` を入れかえるだけです。ラベル・ボタン・アイコン・★は、`render` が新しいデータからカードを作り直すので、自動的にそろいます。書き換え忘れが起きる余地がありません。

#### イベントの委任と data 属性

カードは `render` のたびに作り直されるので、カードのボタンに `addEventListener` で処理を取りつけても、次の `render` で消えてしまいます。そこで、第15章で説明した「イベントの委任」を使っています。カードを入れる親の `bookList` で、クリックを1回だけ待ちます。`bookList` 自体は作り直されないので、ずっと待ち続けられます。

どのボタンが押されたかは、`data-` 属性で判断します。

| 属性 | 読み方 | 意味 |
|---|---|---|
| `data-action="toggle"` | `button.dataset.action` | どの操作のボタンか |
| `data-id="3"` | `button.dataset.id` | どの本のボタンか |

`dataset` で読んだ値は文字列なので、`Number()` で数に変えてから使っています。

`event.target.closest("[data-action]")` で探しているのは、ボタンの中の文字がクリックされた場合にも、ボタンを見つけられるようにするためです。

#### 第13章と比べてみる

第13章と第20章で、「読んだ！」ボタンを押したときの処理を比べてみましょう。

| | 第13章（命令的） | 第20章（データ中心） |
|---|---|---|
| やること | 変わる場所を探して、一つひとつ書き換える | データを変えるだけ |
| 書く必要があるもの | `updateCard`、`setupCard`、`createBookCard` | `toggleBook` と、カードの形（`BookCard`） |
| 新しく作ったカード | イベントの取りつけが必要 | 何もしなくてよい |
| 書き換え忘れ | 起こりうる（★の表示） | 起こらない |
| 「読んだ本は何冊？」 | 画面を調べて数える | `state.books` を数える |

## この章のまとめ

- 画面を作るのに必要なデータを state にまとめ、state を変えるのは `setState` だけにしました
- `setState` が state を変えると、`render` が画面を作り直します
- データの追加・切り替え・削除は、元の配列を変えずに、新しい配列を作って行います
- 作り直されるカードのボタンは、イベントの委任と `data-` 属性で扱います
- 「どこを書き換えるか」を考えなくてよくなり、書き換え忘れが起こらなくなりました

次の章では、この仕組みの上に、絞り込み・検索・記録の表示を作り、「ほんだな」を完成させます。
