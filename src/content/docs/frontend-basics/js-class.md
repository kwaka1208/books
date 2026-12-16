---
title: "第11章 作品づくり：クラスを切り替えて見た目を変える"
sidebar:
  order: 11
---

JavaScript で最初に作るのは、「ボタンを押すと、要素のクラスが切り替わる」という仕組みです。見た目そのものは CSS にまかせ、JavaScript はクラスをつけたり外したりするだけ。これが、JavaScript で見た目を変えるときの基本の考え方です。

この章では、ダークモードの切り替えボタンと、「読んだ！」ボタンを作ります。

この章の完成見本：`steps/11-js-class/`

## 1. JavaScript のファイルをつなぐ

### やること

1. `work` フォルダに、新しいファイル `script.js` を作り、次の1行を書きます

```js title="work/script.js"
console.log("script.js を読み込みました");
```

2. `index.html` の `<head>` の中、`<link>` の下に、次の1行を書き足します

```html title="work/index.html"
  <link rel="stylesheet" href="style.css">
  <script src="script.js" defer></script>
</head>
```

3. ブラウザでページを読み込み直し、開発者ツールの「Console」タブを開きます

### 結果

コンソールに「script.js を読み込みました」と表示されます。

### なにが起きたか

`<script src="script.js">` で、JavaScript のファイルを読み込みました。

`defer` は、「HTML を最後まで読み終えてから、このプログラムを実行して」という指定です。JavaScript はページの要素を操作するので、要素ができあがる前に実行されると、操作する相手が見つかりません。`defer` をつけておけば、その心配がなくなります。

## 2. ダークモードの切り替えボタン

第8章では、OS の設定に合わせてダークモードにしました。今度は、ボタンで切り替えられるようにします。

### やること

1. `index.html` のヘッダーの「使い方」ボタンを、次のように書き換えます

```html title="work/index.html"
      <div class="header-buttons">
        <button type="button" class="button button-ghost" popovertarget="help">使い方</button>
        <button type="button" class="button button-ghost" id="theme-toggle">ダークモード</button>
      </div>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
.header-buttons {
  display: flex;
  gap: 8px;
}

/* --- ボタンで切り替えるダークモード --- */
/* <html> に theme-dark というクラスがついたら、色の変数を差し替える */
:root.theme-dark {
  --color-bg: #1d2125;
  --color-surface: #262b30;
  --color-text: #e8e6e3;
  --color-muted: #a5a29c;
  --color-primary: #5fa8cc;
  --color-border: #3a4047;
}

.theme-dark .badge {
  background-color: #3a4047;
}

.theme-dark input,
.theme-dark textarea {
  background-color: #1d2125;
  color: var(--color-text);
}
```

3. `script.js` の中身を、次のように書き換えます

```js title="work/script.js"
// --- ダークモードの切り替え ---

// 1. 操作したい要素を探して、変数に入れておく
const themeToggle = document.querySelector("#theme-toggle");

// 2. 「クリックされたら、この関数を実行して」とお願いする
themeToggle.addEventListener("click", () => {
  // <html> 要素に theme-dark クラスをつけたり外したりする
  document.documentElement.classList.toggle("theme-dark");

  // 今の状態に合わせて、ボタンの文字も変える
  if (document.documentElement.classList.contains("theme-dark")) {
    themeToggle.textContent = "ライトモード";
  } else {
    themeToggle.textContent = "ダークモード";
  }
});
```

### 結果

ヘッダーに「ダークモード」ボタンが増えます。押すとページが暗い色になり、ボタンの文字が「ライトモード」に変わります。もう一度押すと元に戻ります。

開発者ツールの「Elements」タブで一番上の `<html>` 要素を見ながらボタンを押すと、`class="theme-dark"` がついたり消えたりするのがわかります。

### なにが起きたか

このプログラムは、次の3つの手順でできています。JavaScript でページを操作するときは、ほとんどがこの形です。

1. 操作したい要素を探す（`querySelector`）
2. 何かが起きたときに実行する処理を登録する（`addEventListener`）
3. 要素を書き換える（`classList`、`textContent`）

#### 要素を探す

`document.querySelector("#theme-toggle")` は、ページの中から `id="theme-toggle"` の要素を探して返します。`document` はページ全体を表すオブジェクトです。

カッコの中には、CSS と同じセレクターを書きます。`"#theme-toggle"` は id、`".book"` はクラスで探します。CSS で学んだセレクターが、そのまま JavaScript でも使えます。

`document.documentElement` は、ページの一番外側の `<html>` 要素を表します。

#### 起きたことに反応する

`themeToggle.addEventListener("click", 関数)` は、「`themeToggle` がクリックされたら、この関数を実行して」という登録です。

クリックのように、ページの上で起きる出来事を「イベント」と呼びます。

| イベント | いつ起きるか |
|---|---|
| `click` | クリックされたとき |
| `input` | 入力欄の中身が変わったとき（1文字ごと） |
| `change` | 選択肢などの値が確定したとき |
| `submit` | フォームが送信されるとき |
| `keydown` | キーが押されたとき |

`() => { ... }` は、関数の短い書き方（アロー関数）です。`function () { ... }` とほぼ同じ意味です。くわしくは第16章で説明します。

#### 要素を書き換える

| 書き方 | 意味 |
|---|---|
| `要素.classList.toggle("クラス名")` | クラスがなければつけ、あれば外す |
| `要素.classList.add("クラス名")` | クラスをつける |
| `要素.classList.remove("クラス名")` | クラスを外す |
| `要素.classList.contains("クラス名")` | クラスがついているか調べる（`true` / `false`） |
| `要素.textContent = "文字"` | 要素の中の文字を書き換える |

JavaScript が直接変えたのは、`<html>` のクラスだけです。暗い色にする指定は、すべて CSS に書いてあります。JavaScript は「状態を切り替える」、CSS は「状態に合わせた見た目を決める」という役割分担です。

この分担を守ると、「ダークモードの色を変えたい」ときは CSS だけを直せばよく、JavaScript をさわる必要がありません。

## 3. 「読んだ！」ボタン

次は、本ごとに「読んだ！」ボタンをつけ、押すと「読みたい」と「読んだ」が切り替わるようにします。

### やること

1. `index.html` の3冊の本の `<article>` の最後（`</article>` の直前）に、ボタンを書き足します。読んだ本と読みたい本で、ボタンの文字を変えます

```html title="work/index.html"
          <!-- 読んだ本（吾輩は猫である・銀河鉄道の夜）-->
          <p class="book-actions">
            <button type="button" class="button-small toggle-done">読みたいに戻す</button>
          </p>
        </article>
```

```html title="work/index.html"
          <!-- 読みたい本（走れメロス）-->
          <p class="book-actions">
            <button type="button" class="button-small toggle-done">読んだ！</button>
          </p>
        </article>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- カードの中の小さなボタン --- */
.book-actions {
  margin: auto 0 0; /* カードの一番下に寄せる */
  padding-top: 12px;
  display: flex;
  gap: 8px;
}

.button-small {
  padding: 4px 12px;
  border: 1px solid var(--color-border);
  border-radius: 999px;
  background-color: var(--color-surface);
  color: var(--color-text);
  font-size: 0.85rem;
  cursor: pointer;
}

.button-small:hover {
  border-color: var(--color-primary);
  color: var(--color-primary);
}
```

3. `script.js` の最後に、次の内容を書き足します

```js title="work/script.js"
// --- 「読んだ！」ボタン ---

// .toggle-done のボタンは複数あるので、querySelectorAll で全部集める
const toggleButtons = document.querySelectorAll(".toggle-done");

toggleButtons.forEach((button) => {
  button.addEventListener("click", () => {
    // ボタンを含んでいるカード（article）を探す
    const card = button.closest(".book");
    const badge = card.querySelector(".badge");

    // カードの is-done クラスを切り替える
    card.classList.toggle("is-done");

    // クラスの有無に合わせて、文字を書き換える
    if (card.classList.contains("is-done")) {
      badge.textContent = "読んだ";
      button.textContent = "読みたいに戻す";
    } else {
      badge.textContent = "読みたい";
      button.textContent = "読んだ！";
    }
  });
});
```

### 結果

各カードの一番下にボタンが表示されます。「走れメロス」の「読んだ！」を押すと、ラベルが青緑色の「読んだ」に変わり、ボタンは「読みたいに戻す」になります。

第8章で作った「読みたい本だけ表示する」にチェックを入れてから押してみてください。「読んだ」にした本は、その場で一覧から消えます。

### なにが起きたか

`querySelectorAll(".toggle-done")` は、当てはまる要素を「全部」集めて返します。`querySelector` は最初の1つだけを返すので、複数の要素を扱うときは `querySelectorAll` を使います。

集めた要素の1つずつに同じ処理をするのが `forEach` です。`toggleButtons.forEach((button) => { ... })` は、「集めたボタンを1つずつ `button` という名前で取り出して、`{ }` の中を実行する」という意味です。ここでは、3つのボタンそれぞれにクリックの処理を登録しています。

`button.closest(".book")` は、ボタンから外側に向かってたどり、最初に見つかった `.book` の要素を返します。押されたボタンが「どのカードのボタンか」を知るために使っています。

`card.querySelector(".badge")` のように、`document` ではなく要素の `querySelector` を使うと、その要素の中だけを探します。

`is-done` クラスを切り替えるだけで、ラベルの色（第6章）も、絞り込み（第8章）も、CSS に書いた指定がそのまま働きました。クラスを使って JavaScript と CSS をつなぐと、このように、あとから足した機能とも自然に組み合わさります。

:::note
読み込み直すと、切り替えた状態は元に戻ります。HTML ファイルそのものは書き換わっていないからです。状態を保存する方法は、第18章で扱います。
:::

## この章のまとめ

- JavaScript でページを操作するときは「探す → イベントを登録する → 書き換える」が基本の形です
- `querySelector` / `querySelectorAll` には、CSS と同じセレクターを書きます
- `classList` でクラスを切り替え、見た目は CSS にまかせます
- `closest` で、押されたボタンを含む要素を探せます

完成見本 `steps/11-js-class/` と見比べて、動きを確かめておきましょう。
