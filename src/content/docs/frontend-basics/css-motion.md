---
title: "第8章 作品づくり：CSSだけでつける動き"
sidebar:
  order: 8
---

「動き」というと JavaScript の出番だと思うかもしれません。しかし、マウスを乗せたときの変化、なめらかなアニメーション、ダークモード、さらには表示の絞り込みまで、CSS だけでできることはたくさんあります。

この章の完成見本：`steps/08-css-motion/`

## 1. マウスを乗せたときに変化させる

### やること

`style.css` の最後に、次の内容を書き足します。

```css title="work/style.css"
/* --- ページ内リンクでなめらかにスクロール --- */
html {
  scroll-behavior: smooth;
}

/* --- マウスを乗せたときの変化（:hover と transition） --- */
.book {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.book:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
}

.button {
  transition: background-color 0.2s, color 0.2s;
}

.button:hover {
  background-color: var(--color-accent);
  border-color: var(--color-accent);
  color: #ffffff;
}

/* キーボードで選んだときに、どこにいるか見えるようにする */
a:focus-visible,
button:focus-visible,
input:focus-visible,
textarea:focus-visible,
summary:focus-visible {
  outline: 3px solid var(--color-accent);
  outline-offset: 2px;
}
```

### 結果

- 本のカードにマウスを乗せると、カードがふわっと少し浮き上がり、影がつきます
- ボタンにマウスを乗せると、赤い色にゆっくり変わります
- ヘッダーのリンクを押すと、ページがなめらかにスクロールします
- Tab キーを何度か押すと、選ばれているリンクやボタンに赤い枠が出ます

### なにが起きたか

`:hover` のように `:` で始まる部分は「疑似クラス」と呼ばれ、要素の状態を表します。`.book:hover` は「マウスが乗っているときの `.book`」という意味です。

| 疑似クラス | どんなとき |
|---|---|
| `:hover` | マウスが乗っているとき |
| `:focus-visible` | キーボードなどで選ばれているとき |
| `:checked` | チェックボックスやラジオボタンが選ばれているとき |
| `:disabled` | ボタンなどが押せない状態のとき |
| `:nth-child(2)` | 親の中で2番目の要素 |

`transition` は「変化にかける時間」を決めるプロパティです。これがないと、マウスを乗せた瞬間にパッと変わります。`transform 0.2s ease` は「`transform` の変化に 0.2 秒かけ、最初と最後をゆっくりにする」という意味です。

`transform: translateY(-4px);` は、要素を上に 4px ずらす指定です。`transform` は、ほかの要素の配置に影響を与えずに、見た目だけを動かしたり、回したり、拡大したりできます。

`:focus-visible` の指定は、マウスを使わずキーボードで操作する人のためのものです。今どこが選ばれているかが見えないと、キーボードだけではページを操作できません。

## 2. 表示されるときのアニメーション

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- 表示されるときのアニメーション（@keyframes） --- */
@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.book {
  animation: fade-in 0.5s ease both;
}

.book:nth-child(2) { animation-delay: 0.1s; }
.book:nth-child(3) { animation-delay: 0.2s; }

/* --- 開け閉め（details）の見た目 --- */
.book-memo summary {
  cursor: pointer;
  color: var(--color-primary);
  font-size: 0.9rem;
}

.book-memo[open] summary {
  color: var(--color-accent);
}
```

### 結果

ページを読み込み直すと、本のカードが下から少しずつ浮かび上がるように表示されます。1枚目、2枚目、3枚目と、少しずつ遅れて表示されます。

メモを開くと、「メモを見る」の文字が赤くなります。

### なにが起きたか

`@keyframes` は、アニメーションの流れを決める書き方です。`from`（始まり）と `to`（終わり）の見た目を書くと、その間をブラウザがなめらかにつないでくれます。

`animation: fade-in 0.5s ease both;` で、`.book` に `fade-in` という名前のアニメーションを 0.5 秒かけて再生させています。`both` は、始まる前は `from` の見た目、終わったあとは `to` の見た目を保つ、という意味です。

`transition` は「状態が変わったときの変化」、`animation` は「状態に関係なく再生する動き」と覚えておくとよいでしょう。

`.book-memo[open]` は、「`open` 属性がついている `.book-memo`」という意味です。`<details>` は、開いているときに自動で `open` 属性がつきます。属性の有無で見た目を変えられます。

## 3. チェックボックスで絞り込む

ここで、ふつうは JavaScript で作る機能を、CSS だけで作ってみます。「読みたい本だけ表示する」チェックボックスです。

### やること

1. `index.html` の「本の一覧」の見出しのすぐ下に、チェックボックスを書き足します

```html title="work/index.html"
      <h2 class="section-title">本の一覧</h2>
      <p class="filter">
        <label><input type="checkbox" id="only-want"> 読みたい本だけ表示する</label>
      </p>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- チェックボックスで絞り込む（:checked と :has） --- */
.filter {
  margin-top: -8px;
}

body:has(#only-want:checked) .book.is-done {
  display: none;
}
```

### 結果

チェックボックスにチェックを入れると、読んだ本（`is-done` クラスのついた本）が消えて、「走れメロス」だけが表示されます。チェックを外すと元に戻ります。

![CSSだけで絞り込んだところ](../../../assets/images/frontend-basics/08-filter.png)

### なにが起きたか

`:has()` は、「中に〇〇を持っている要素」を選ぶ疑似クラスです。

`body:has(#only-want:checked) .book.is-done` を分解すると、次のようになります。

| 部分 | 意味 |
|---|---|
| `body:has(#only-want:checked)` | チェックが入った `#only-want` を中に持っている `body` |
| `.book.is-done` | その中の、`book` と `is-done` の両方のクラスを持つ要素 |

`#only-want` の `#` は、`id` で要素を選ぶ書き方です。`.book.is-done` のように空白をあけずにつなげると、「両方のクラスを持つ要素」という意味になります。

`:has()` は 2023 年ごろから主要なブラウザで使えるようになりました。以前は、このような「ある要素の状態によって、別の要素の見た目を変える」には JavaScript が必要でした。

ただし、この方法には限界があります。CSS は、HTML にすでに書いてある要素の見た目を変えることしかできません。「読んだ本が何冊あるか数える」「検索した文字に合う本だけ表示する」といったことはできません。それは JavaScript の仕事です（第21章）。

## 4. 入力のまちがいを色で知らせる

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- 入力チェックの結果を色で伝える（:user-invalid） --- */
input:user-invalid {
  border-color: var(--color-accent);
  background-color: #fff3f4;
}
```

### 結果

評価の欄に「9」と入れて、別の欄をクリックすると、評価の欄が赤い枠になります。正しい値に直すと元に戻ります。

### なにが起きたか

`:user-invalid` は、「利用者が入力したあとで、HTML の入力ルール（第4章で書いた `required` や `max` など）に合っていない入力欄」を表す疑似クラスです。HTML で決めたルールと、CSS の見た目が、JavaScript なしでつながっています。

似たものに `:invalid` もありますが、こちらはまだ何も入力していない最初の状態でも当てはまるので、ページを開いた瞬間から必須の欄が赤くなってしまいます。

## 5. ダークモードに対応する

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- ダークモード（OS の設定に合わせる） --- */
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg: #1d2125;
    --color-surface: #262b30;
    --color-text: #e8e6e3;
    --color-muted: #a5a29c;
    --color-primary: #5fa8cc;
    --color-border: #3a4047;
  }

  .badge {
    background-color: #3a4047;
  }

  input,
  textarea {
    background-color: #1d2125;
    color: var(--color-text);
  }
}

/* --- 動きを減らす設定の人には、アニメーションを止める --- */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}
```

### 結果

パソコンやスマートフォンの設定をダークモードにすると、「ほんだな」も暗い色になります。

![ダークモードの「ほんだな」](../../../assets/images/frontend-basics/08-dark.png)

OS の設定を変えずに試すには、開発者ツールを使います。Chrome や Edge では、開発者ツールの右上の「︙」→「その他のツール」→「レンダリング」を開き、「CSS メディア機能 prefers-color-scheme をエミュレート」で「dark」を選びます。

### なにが起きたか

`@media (prefers-color-scheme: dark)` は、「利用者がダークモードを選んでいるとき」に当てはまるメディアクエリです。

第6章で色を CSS 変数にまとめておいたので、ダークモードでは変数の値を差し替えるだけで済みました。もし色をあちこちに直接書いていたら、すべての場所を書き直す必要がありました。

`prefers-reduced-motion: reduce` は、「動きを減らす」設定をしている利用者のためのメディアクエリです。画面の動きで気分が悪くなる人もいるので、その設定のときはアニメーションを止めます。

`!important` は、ほかの指定より優先させる強い指定です。ふだんは使わないほうがよいものですが、このように「どんな指定よりも確実に止めたい」場面では使われます。優先順位については、次の章でくわしく説明します。

## この章のまとめ

- `:hover` などの疑似クラスで、要素の状態に合わせて見た目を変えられます
- `transition` で変化をなめらかにし、`@keyframes` と `animation` でアニメーションを作れます
- `:has()` と `:checked` を組み合わせると、CSS だけで表示を絞り込めます
- `prefers-color-scheme` で、利用者の設定に合わせたダークモードを作れます
- ただし、CSS は「すでにある要素の見た目」を変えることしかできません

次の章では、CSS のしくみを整理します。
