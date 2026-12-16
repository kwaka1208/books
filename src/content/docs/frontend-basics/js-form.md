---
title: "第12章 作品づくり：フォームの入力を受け取る"
sidebar:
  order: 12
---

第4章で作ったフォームは、HTML だけでは入力内容を受け取ることができませんでした。この章では、JavaScript で入力欄の値を読み取り、画面に表示します。

ここで大事になるのが、`value` と `textContent` のちがいです。

この章の完成見本：`steps/12-js-form/`

## 1. メモの文字数を数える

### やること

1. `index.html` のメモの `<textarea>` の下に、文字数を表示する場所を書き足します

```html title="work/index.html"
          <textarea id="memo" name="memo" rows="3" maxlength="200"></textarea>
          <span class="memo-count" id="memo-count">0 / 200</span>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 入力の文字数とメッセージ --- */
.memo-count {
  display: block;
  text-align: right;
  font-size: 0.8rem;
  color: var(--color-muted);
}

.memo-count.is-over {
  color: var(--color-accent);
  font-weight: bold;
}

.form-message {
  grid-column: 1 / -1;
  margin: 0;
  color: var(--color-primary);
  font-weight: bold;
}
```

3. `script.js` の最後に、次の内容を書き足します

```js title="work/script.js"
// --- メモの文字数を数える ---
const memoInput = document.querySelector("#memo");
const memoCount = document.querySelector("#memo-count");

// input イベントは、1文字入力するたびに起きる
memoInput.addEventListener("input", () => {
  const length = memoInput.value.length; // 入力欄の中身は value で読む
  memoCount.textContent = `${length} / 200`; // 画面の文字は textContent で書く

  // 残り20文字を切ったら色を変える
  memoCount.classList.toggle("is-over", length > 180);
});
```

### 結果

メモの欄に文字を入力すると、右下の「0 / 200」の数字が、1文字ごとに増えていきます。181文字を超えると、数字が赤く太くなります。

### なにが起きたか

`input` イベントは、入力欄の中身が変わるたびに起きます。キーを1つ打つたびに処理が実行されるので、文字数がすぐに反映されます。

ここで、2種類の「中身」を使い分けています。

| 書き方 | 何の中身か | 使う要素 |
|---|---|---|
| `要素.value` | 入力欄に、利用者が入力した値 | `<input>`、`<textarea>`、`<select>` |
| `要素.textContent` | 要素の中に書かれている文字 | `<p>`、`<span>`、`<h1>` など、ほとんどの要素 |

入力欄に入力された文字は、HTML の中身としてではなく、入力欄の「値」として持たれています。そのため、`memoInput.textContent` では入力した文字を読めません。「入力欄は `value`、それ以外は `textContent`」と覚えておきましょう。

`` `${length} / 200` `` のように `` ` ``（バッククォート）で囲んだ文字列の中では、`${ }` の中に変数や計算を書いて、文字列に埋め込めます。これを「テンプレートリテラル」と呼びます。

`.length` は、文字列の文字数や、配列の個数を表します。

`classList.toggle("is-over", length > 180)` のように2つ目に `true` / `false` を渡すと、「`true` ならつける、`false` なら外す」という意味になります。

## 2. 「追加する」を押したときの処理

### やること

1. `index.html` の `<form>` に `id` をつけ、ボタンの `<p>` の下にメッセージを出す場所を書き足します

```html title="work/index.html"
      <form class="book-form" id="book-form" action="#add">
```

```html title="work/index.html"
        <p class="form-actions">
          <button type="submit" class="button">追加する</button>
          <button type="reset" class="button button-ghost">入力を消す</button>
        </p>
        <p class="form-message" id="form-message" aria-live="polite"></p>
      </form>
```

2. `script.js` の最後に、次の内容を書き足します

```js title="work/script.js"
// --- 「追加する」が押されたとき ---
const form = document.querySelector("#book-form");
const formMessage = document.querySelector("#form-message");

form.addEventListener("submit", (event) => {
  // フォームの本来の動き（ページを読み込み直す）を止める
  event.preventDefault();

  // 入力された値を読み取る
  const title = document.querySelector("#title").value;
  const author = document.querySelector("#author").value;
  const status = form.elements.status.value; // ラジオボタンは、選ばれているものの value
  const rating = Number(document.querySelector("#rating").value); // 文字を数に変える

  // 読み取った値で、メッセージを組み立てて表示する
  const statusText = status === "done" ? "読んだ" : "読みたい";
  const authorText = author === "" ? "著者不明" : author;
  formMessage.textContent =
    `「${title}」（${authorText}）を「${statusText}」・評価${rating}で受け付けました。`;
});

// 「入力を消す」が押されたら、メッセージと文字数も元に戻す
form.addEventListener("reset", () => {
  formMessage.textContent = "";
  memoCount.textContent = "0 / 200";
  memoCount.classList.remove("is-over");
});
```

### 結果

タイトルに「坊っちゃん」、著者に「夏目漱石」を入れ、「読んだ」を選んで「追加する」を押すと、ボタンの下に次のように表示されます。

```
「坊っちゃん」（夏目漱石）を「読んだ」・評価3で受け付けました。
```

第4章のときとちがって、ページは読み込み直されず、アドレス欄も変わりません。

タイトルを空にして「追加する」を押すと、第4章と同じように注意が出て、メッセージは表示されません。

### なにが起きたか

#### フォームの本来の動きを止める

`submit` イベントは、フォームが送信されようとしたときに起きます。何もしなければ、第4章で見たとおり、ページが読み込み直されてしまいます。

`event.preventDefault()` は、「ブラウザが本来するはずだった動きを止めて」という命令です。イベントに登録した関数は、起きたイベントの情報（`event`）を受け取れるので、それを使って止めています。

HTML の入力ルール（`required` や `max`）のチェックは、`submit` イベントの前に行われます。ルールに合わない入力があると、`submit` イベント自体が起きません。HTML の機能と JavaScript が、うまく役割分担しています。

#### 値を読み取る

`form.elements.status` は、フォームの中の `name="status"` の入力欄を表します。ラジオボタンの場合、`.value` で「選ばれているものの `value`」を読めます。

入力欄から読んだ値は、数を入れる欄（`type="number"`）でも、いつも文字列です。数として扱うために `Number()` で変換しています。変換しないと、あとで計算をしたときに `"3" + 1` が `"31"` になってしまいます。

#### 短い条件の書き方

`status === "done" ? "読んだ" : "読みたい"` は、「`status` が `"done"` なら `"読んだ"`、そうでなければ `"読みたい"`」という意味です。`条件 ? はいの値 : いいえの値` の形で、`if` 文を1行で書けます。これを「三項演算子」と呼びます。

#### aria-live

メッセージの `<p>` につけた `aria-live="polite"` は、読み上げソフトに「この中身が変わったら、読み上げてほしい」と伝える属性です。画面の一部が変わっても、目の見えない利用者は気づけません。JavaScript で文字を書き換える場所には、この属性をつけておくと親切です。

## 3. textContent に HTML を入れるとどうなるか

試しに、タイトルに `<b>坊っちゃん</b>` と入力して「追加する」を押してみてください。

メッセージには `<b>坊っちゃん</b>` という文字が、そのまま表示されます。太字にはなりません。

`textContent` は、入れた値を「ただの文字」として扱います。タグのように見える文字が入っていても、HTML としては解釈しません。

これはとても大事な性質です。もし入力された文字を HTML として扱うと、悪意のある人が `<script>` のようなタグを入力して、ページに好きなプログラムを紛れこませられてしまいます。利用者が入力した文字を画面に表示するときは、`textContent` を使うのが安全です。第17章で、この問題にもう一度向き合います。

## この章のまとめ

- 入力欄の値は `value`、要素の中の文字は `textContent` で読み書きします
- `input` イベントで、入力のたびに処理を実行できます
- `submit` イベントで `event.preventDefault()` を呼ぶと、ページの読み込み直しを止められます
- 入力欄から読んだ値は文字列なので、数として使うときは `Number()` で変換します
- `textContent` は値を「ただの文字」として扱うので、利用者の入力を表示するときも安全です

まだ、本は一覧に増えません。次の章で、要素そのものを作って追加します。
