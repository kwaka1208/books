---
title: "第13章 作品づくり：要素の追加・削除と属性の操作"
sidebar:
  order: 13
---

いよいよ、フォームに入力した本を一覧に追加できるようにします。JavaScript で新しい要素を作ってページに入れ、いらなくなった要素は取り除きます。あわせて、クラス以外の属性（画像の `src`、ボタンの `disabled` など）の操作も学びます。

この章の完成見本：`steps/13-js-elements/`

この章では `script.js` の書き換えが多くなります。完成見本の `steps/13-js-elements/script.js` を横に開いて、見比べながら進めてください。

## 1. 「追加する」ボタンを押せなくする

まずは、タイトルが空のあいだは「追加する」を押せないようにします。

### やること

1. `index.html` の「追加する」ボタンに、`id` と `disabled` 属性をつけます

```html title="work/index.html"
          <button type="submit" class="button" id="submit-button" disabled>追加する</button>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 押せないボタン --- */
.button:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

.button:disabled:hover {
  background-color: var(--color-primary);
  border-color: var(--color-primary);
}

.button-ghost:disabled:hover {
  background-color: transparent;
  color: var(--color-primary);
}
```

3. `script.js` の、メモの文字数の処理の下に、次の内容を書き足します

```js title="work/script.js"
// --- タイトルが空のあいだは「追加する」を押せなくする ---
const titleInput = document.querySelector("#title");
const submitButton = document.querySelector("#submit-button");

titleInput.addEventListener("input", () => {
  // trim() は前後の空白を取り除く。空白だけのタイトルも「空」とみなす
  submitButton.disabled = titleInput.value.trim() === "";
});
```

### 結果

ページを開いた直後は、「追加する」ボタンがうすくなって押せません。タイトルに1文字でも入れると押せるようになり、消すとまた押せなくなります。

### なにが起きたか

`disabled` は、ボタンや入力欄を「使えない状態」にする属性です。HTML に書いておくと、最初から押せない状態になります。

JavaScript では、`submitButton.disabled = true` で押せなくし、`false` で押せるようにできます。

`titleInput.value.trim() === ""` は、「前後の空白を除いたタイトルが空か」を `true` / `false` で表します。その結果を、そのまま `disabled` に入れています。

HTML の属性の多くは、このように JavaScript の要素のプロパティとして読み書きできます。

| HTML の属性 | JavaScript での書き方 |
|---|---|
| `disabled` | `要素.disabled = true` |
| `src="..."` | `要素.src = "..."` |
| `href="..."` | `要素.href = "..."` |
| `class="..."` | `要素.className = "..."`（`class` ではない点に注意） |
| `hidden` | `要素.hidden = true` |

プロパティが用意されていない属性は、`setAttribute` と `getAttribute` で読み書きします。

```js
toggleButton.setAttribute("aria-pressed", "true"); // 属性をつける・変える
toggleButton.getAttribute("aria-pressed"); // "true"
toggleButton.removeAttribute("aria-pressed"); // 属性を取り除く
```

## 2. 本の状態に合わせて、カードを整える関数

カードの「読んだ」「読みたい」を切り替えるとき、変えるべきところは、ラベルの文字・ボタンの文字・アイコンの画像と、いくつもあります。これを1つの関数にまとめます。

### やること

1. `index.html` のカードのボタンを、「読んだ！」ボタンと「削除」ボタンの2つにします。読んだ本は次のとおりです

```html title="work/index.html"
          <p class="book-actions">
            <button type="button" class="button-small toggle-done" aria-pressed="true">読みたいに戻す</button>
            <button type="button" class="button-small delete-book">削除</button>
          </p>
```

読みたい本（走れメロス）は、`aria-pressed="false"`、ボタンの文字は「読んだ！」にします。

2. `script.js` の「読んだ！」ボタンの部分（第11章で書いた `toggleButtons` の部分）を消して、代わりに次の内容を書きます

```js title="work/script.js"
// --- カードの見た目を「読んだ／読みたい」に合わせる ---
function updateCard(card) {
  const isDone = card.classList.contains("is-done");
  const badge = card.querySelector(".badge");
  const icon = card.querySelector(".book-icon");
  const toggleButton = card.querySelector(".toggle-done");

  badge.textContent = isDone ? "読んだ" : "読みたい";
  toggleButton.textContent = isDone ? "読みたいに戻す" : "読んだ！";

  // 属性を書き換える
  icon.src = isDone ? "images/book-open.svg" : "images/book-closed.svg";
  toggleButton.setAttribute("aria-pressed", String(isDone));
}

// --- 1枚のカードに、ボタンの動きを取りつける ---
function setupCard(card) {
  const toggleButton = card.querySelector(".toggle-done");
  const deleteButton = card.querySelector(".delete-book");

  toggleButton.addEventListener("click", () => {
    card.classList.toggle("is-done");
    updateCard(card);
  });

  deleteButton.addEventListener("click", () => {
    const title = card.querySelector(".book-title").textContent;
    // confirm は「OK」なら true、「キャンセル」なら false を返す
    if (confirm(`「${title}」を削除しますか？`)) {
      card.remove(); // 要素をページから取り除く
    }
  });
}

// 最初から HTML に書いてあるカードに、動きを取りつける
document.querySelectorAll(".book").forEach((card) => {
  setupCard(card);
});
```

### 結果

- 「走れメロス」の「読んだ！」を押すと、ラベルとボタンの文字に加えて、アイコンが閉じた本から開いた本の画像に変わります
- 「削除」を押すと「〜を削除しますか？」という確認が出て、「OK」を押すとカードが消えます

### なにが起きたか

`icon.src = ...` で `<img>` の `src` 属性を書き換えると、表示される画像が変わります。

`aria-pressed` は、「このボタンは押された状態か」を読み上げソフトに伝える属性です。見た目では、ボタンの文字が変わるので状態がわかりますが、読み上げソフトにも同じ情報を伝えます。`String(isDone)` は、`true` / `false` を `"true"` / `"false"` という文字列に変える書き方です。

`card.remove()` は、要素をページから取り除きます。

`confirm()` は、ブラウザが用意している確認の小窓を出す関数です。「OK」なら `true`、「キャンセル」なら `false` を返すので、`if` で分けています。

処理を `updateCard` と `setupCard` という関数にまとめたのは、次の手順で「新しく作ったカード」にも同じ処理を使うためです。

## 3. 新しいカードを作って追加する

### やること

1. `script.js` の `setupCard` の処理の下に、カードを組み立てる関数を書き足します

```js title="work/script.js"
// --- 新しいカードを組み立てる ---
function createBookCard(book) {
  const card = document.createElement("article");
  card.className = "book";
  if (book.status === "done") {
    card.classList.add("is-done");
  }

  const icon = document.createElement("img");
  icon.className = "book-icon";
  icon.alt = "";
  icon.width = 40;
  icon.height = 40;

  const title = document.createElement("h3");
  title.className = "book-title";
  title.textContent = book.title;

  const author = document.createElement("p");
  author.className = "book-author";
  author.textContent = book.author || "著者不明";

  const meta = document.createElement("p");
  meta.className = "book-meta";
  const badge = document.createElement("span");
  badge.className = "badge";
  meta.append(badge);
  if (book.status === "done") {
    const stars = document.createElement("span");
    stars.className = "stars";
    stars.textContent = " " + "★".repeat(book.rating) + "☆".repeat(5 - book.rating);
    meta.append(stars);
  }

  const actions = document.createElement("p");
  actions.className = "book-actions";
  const toggleButton = document.createElement("button");
  toggleButton.type = "button";
  toggleButton.className = "button-small toggle-done";
  const deleteButton = document.createElement("button");
  deleteButton.type = "button";
  deleteButton.className = "button-small delete-book";
  deleteButton.textContent = "削除";
  actions.append(toggleButton, deleteButton);

  card.append(icon, title, author, meta);

  // メモがあるときだけ、開け閉めできる部分をつける
  if (book.memo !== "") {
    const details = document.createElement("details");
    details.className = "book-memo";
    const summary = document.createElement("summary");
    summary.textContent = "メモを見る";
    const memo = document.createElement("p");
    memo.textContent = book.memo;
    details.append(summary, memo);
    card.append(details);
  }

  card.append(actions);

  updateCard(card);
  setupCard(card);
  return card;
}
```

2. `script.js` の `submit` の処理（第12章で書いた部分）を、次のように書き換えます

```js title="work/script.js"
// --- 「追加する」が押されたとき ---
const form = document.querySelector("#book-form");
const formMessage = document.querySelector("#form-message");
const bookList = document.querySelector(".book-list");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  // 入力された値を、1冊分のデータ（オブジェクト）にまとめる
  const book = {
    title: titleInput.value.trim(),
    author: document.querySelector("#author").value.trim(),
    status: form.elements.status.value,
    rating: Number(document.querySelector("#rating").value),
    memo: memoInput.value.trim(),
  };

  // カードを作って、一覧の先頭に入れる
  const card = createBookCard(book);
  bookList.prepend(card);

  formMessage.textContent = `「${book.title}」を追加しました。`;
  form.reset();
});

form.addEventListener("reset", () => {
  memoCount.textContent = "0 / 200";
  memoCount.classList.remove("is-over");
  submitButton.disabled = true;
});
```

### 結果

タイトルに「坊っちゃん」、著者に「夏目漱石」と入れて「追加する」を押すと、一覧の先頭に「坊っちゃん」のカードが増えます。フォームは空に戻ります。

追加したカードの「読んだ！」や「削除」も、最初からあったカードと同じように動きます。

### なにが起きたか

#### 要素を作って、入れる

| 書き方 | 意味 |
|---|---|
| `document.createElement("article")` | 新しい `<article>` 要素を作る（まだページには入っていない） |
| `親.append(子1, 子2)` | 親の中の最後に、子を入れる |
| `親.prepend(子)` | 親の中の最初に、子を入れる |
| `要素.remove()` | 要素をページから取り除く |

`createElement` で作った要素は、まだページのどこにもありません。`append` や `prepend` でページの中の要素に入れたときに、はじめて画面に表示されます。

`createBookCard` では、HTML で書けば数行のカードを、要素を1つずつ作っては中に入れる、という手順で組み立てています。かなり長くなりましたが、利用者が入力した文字はすべて `textContent` で入れているので、第12章で見たとおり安全です。

#### データをオブジェクトにまとめる

`submit` の処理では、入力された値をいったん `book` というオブジェクトにまとめてから、`createBookCard(book)` に渡しています。「データ」と「データから要素を作る処理」を分けておくと、カードを作る処理をほかの場所でも使い回せます。

`book.author || "著者不明"` は、「`book.author` が空なら `"著者不明"`」という意味です。`||` は、左の値が空の文字列や `0`、`undefined` などのときに、右の値を使います。

#### イベントの取りつけ忘れに注意

`setupCard` は、最初からあるカードには `querySelectorAll` でまとめて、新しく作ったカードには `createBookCard` の中で、それぞれ呼んでいます。

もし新しいカードで `setupCard` を呼び忘れると、そのカードのボタンを押しても何も起きません。ページを開いたときに `addEventListener` で登録した処理は、そのときにあった要素にしか取りつけられないからです。

この「あとから増えた要素には、自分で処理を取りつけないといけない」という問題は、第15章で、もっと楽に解決する方法を紹介します。

## この章のまとめ

- `disabled`、`src` など多くの属性は、要素のプロパティとして読み書きできます
- そのほかの属性は、`setAttribute` / `getAttribute` で読み書きします
- `createElement` で要素を作り、`append` / `prepend` でページに入れ、`remove` で取り除きます
- あとから作った要素には、イベントの処理を取りつけ直す必要があります

ここまでで、フォームから本を追加できるようになりました。ただ、読み込み直すと、追加した本は消えてしまいます。これは第18章で解決します。
