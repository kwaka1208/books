---
title: "第6章 作品づくり：CSSで見た目を整える"
sidebar:
  order: 6
---

ここからは CSS を使って、「ほんだな」の見た目を整えていきます。この章では、色・文字・余白・枠線といった、見た目の基本を扱います。

この章の完成見本：`steps/06-css-basics/`

## 1. CSS ファイルをつなぐ

### やること

1. `work` フォルダに、新しいファイル `style.css` を作ります
2. `style.css` に次の内容を書きます

```css title="work/style.css"
body {
  background-color: #f7f5f0;
  color: #2b2b2b;
  line-height: 1.7;
}
```

3. `index.html` の `<head>` の中、`<title>` の下に、次の1行を書き足します

```html title="work/index.html"
  <title>ほんだな - わたしの読書記録</title>
  <link rel="stylesheet" href="style.css">
</head>
```

4. ブラウザで `work` のページを読み込み直します（F5 キー、Mac は Command + R）

### 結果

背景がうすいベージュ色になり、行と行の間が少し広がります。

### なにが起きたか

`<link rel="stylesheet" href="style.css">` は、「このページの見た目は `style.css` に書いてあります」とブラウザに伝える1行です。

CSS は、次の形で書きます。

```css
セレクター {
  プロパティ: 値;
  プロパティ: 値;
}
```

| 部分 | 意味 | 例 |
|---|---|---|
| セレクター | どの要素に | `body` |
| プロパティ | 何を | `background-color`（背景の色） |
| 値 | どうする | `#f7f5f0`（色の番号） |

`#f7f5f0` は色を表す番号で、赤・緑・青の量を、2けたずつの16進数（0〜9とa〜fを使う数え方）で表しています。VS Code では、色の番号の左に小さな色見本が表示され、クリックすると色を選び直せます。

## 2. HTML にクラスをつける

CSS で見た目を変えるには、「どの要素に」を指定する必要があります。`body` や `h1` のように要素の名前で指定することもできますが、それだと同じ種類の要素がすべて同じ見た目になってしまいます。

そこで、要素に「クラス」という名札をつけて、名札で指定します。

### やること

`index.html` の要素に、`class` 属性をつけていきます。たとえば本のカードは、次のようにします。

```html title="work/index.html"
      <div class="book-list">
        <article class="book is-done">
          <img class="book-icon" src="images/book-open.svg" alt="" width="40" height="40">
          <h3 class="book-title">吾輩は猫である</h3>
          <p class="book-author">夏目漱石</p>
          <p class="book-meta"><span class="badge">読んだ</span> <span class="stars">★★★★☆</span></p>
          <details class="book-memo">
            <summary>メモを見る</summary>
            <p>猫の目から見た人間たちが、まじめなのにどこかおかしい。</p>
          </details>
        </article>
```

ヘッダーは、次のようにします。

```html title="work/index.html"
  <header class="site-header">
    <div class="container header-inner">
      <div>
        <h1 class="logo">ほんだな</h1>
        <p class="tagline">読みたい本と読んだ本を記録する、わたしだけの本棚です。</p>
      </div>
      <nav class="site-nav">
        <ul>
          ...（リンクはこれまでと同じ）
        </ul>
      </nav>
      <button type="button" class="button button-ghost" popovertarget="help">使い方</button>
    </div>
    <div id="help" class="help" popover>
      ...（中身はこれまでと同じ）
    </div>
  </header>

  <main class="container">
```

ほかの部分にも、同じようにクラスをつけます。つけるクラスの一覧は次のとおりです。

| 場所 | つけるクラス |
|---|---|
| `<header>` | `site-header`（中に `container header-inner` の `<div>` を入れる） |
| `<main>` | `container` |
| 各 `<section>` | `section` |
| 各 `<h2>` | `section-title` |
| 本を囲む `<div>`（新しく足す） | `book-list` |
| 本の `<article>` | `book`。読んだ本には `is-done` も |
| 本の中の要素 | `book-icon`、`book-title`、`book-author`、`book-meta`、`badge`、`stars`、`book-memo` |
| `<form>` | `book-form` |
| フォームの各 `<p>` と `<fieldset>` | `field`。メモの `<p>` は `field field-wide` |
| ボタンが入った `<p>` | `form-actions` |
| 「追加する」ボタン | `button`、「入力を消す」ボタンは `button button-ghost` |
| `<table>` | `stats-table` |
| `<footer>` | `site-footer`（中の `<p>` に `container`） |

また、フォームの `<label>` のあとの `<br>` は、CSS で並べ方を決めるので消しておきます。

:::note
書きかえる量が多いので、完成見本 `steps/06-css-basics/index.html` と見比べながら進めてください。見本の `index.html` を `work` にコピーして、CSS を書くところから始めてもかまいません。
:::

### 結果

見た目は変わりません。クラスは名札なので、つけただけでは何も起きません。

### なにが起きたか

`class="book is-done"` のように、1つの要素に空白で区切って複数のクラスをつけられます。「本のカード」という共通の名札と、「読んだ本」という状態を表す名札を組み合わせています。

クラス名は自由につけられますが、見た目（「赤い」「大きい」など）ではなく、役割（「本のタイトル」「ボタン」など）で名前をつけるのがコツです。見た目で名前をつけると、デザインを変えたときに名前と見た目が合わなくなります。

`is-done` のように「状態」を表すクラスに `is-` をつけるのは、よく使われる習慣です。第11章では、JavaScript でこの `is-done` をつけたり外したりします。

## 3. 色をまとめて管理する

### やること

`style.css` の内容を、次のように書き換えます。

```css title="work/style.css"
/* --- 色や大きさを「変数」としてまとめておく --- */
:root {
  --color-bg: #f7f5f0;
  --color-surface: #ffffff;
  --color-text: #2b2b2b;
  --color-muted: #6b6b6b;
  --color-primary: #2f6f8f;
  --color-accent: #d1495b;
  --color-border: #e2ddd3;
  --radius: 12px;
}

/* --- ページ全体 --- */
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background-color: var(--color-bg);
  color: var(--color-text);
  font-family: "Hiragino Sans", "Noto Sans JP", "Yu Gothic UI", sans-serif;
  line-height: 1.7;
}

a {
  color: var(--color-primary);
}
```

### 結果

文字の形（フォント）が変わり、ページのまわりの白い余白がなくなります。リンクの色が青緑色になります。

### なにが起きたか

`--color-bg` のように `--` で始まる名前は「CSS 変数（カスタムプロパティ）」です。`:root`（ページ全体）で値を決めておき、`var(--color-bg)` で呼び出します。

同じ色をあちこちで使うとき、変数にしておけば、1か所を直すだけで全部の色が変わります。第8章では、この仕組みを使ってダークモードを作ります。

`/* */` で囲んだ部分は「コメント」で、ブラウザには無視されます。メモとして使います。

`*` は「すべての要素」を表すセレクターです。`box-sizing: border-box;` の意味は、このあとの「余白と枠線」で説明します。

`font-family` には、使いたいフォントを順番に書きます。前のフォントがパソコンに入っていなければ、次のフォントが使われます。最後の `sans-serif` は「何かゴシック体のフォント」という意味です。

## 4. カードの見た目を作る

### やること

`style.css` の最後に、次の内容を書き足します。

```css title="work/style.css"
/* --- 中身の幅をそろえる箱 --- */
.container {
  max-width: 960px;
  margin: 0 auto;
  padding: 0 20px;
}

/* --- ヘッダー --- */
.site-header {
  background-color: var(--color-primary);
  color: #ffffff;
  padding: 24px 0;
}

.logo {
  margin: 0;
  font-size: 2rem;
  letter-spacing: 0.1em;
}

.tagline {
  margin: 0;
  font-size: 0.9rem;
  opacity: 0.85;
}

.site-nav a {
  color: #ffffff;
}

/* --- セクション --- */
.section {
  margin: 40px 0;
}

.section-title {
  font-size: 1.4rem;
  border-left: 6px solid var(--color-accent);
  padding-left: 12px;
}

/* --- 本のカード --- */
.book {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  padding: 16px 20px;
  margin-bottom: 16px;
}

.book-title {
  margin: 8px 0 0;
  font-size: 1.15rem;
}

.book-author {
  margin: 0;
  color: var(--color-muted);
  font-size: 0.9rem;
}

.badge {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 999px;
  background-color: #eeeeee;
  font-size: 0.8rem;
}

.is-done .badge {
  background-color: var(--color-primary);
  color: #ffffff;
}

.stars {
  color: #e0a100;
  letter-spacing: 0.1em;
}
```

### 結果

ヘッダーが青緑色の帯になり、本が白いカードの形になります。読んだ本の「読んだ」は青緑色の丸いラベル、読みたい本は灰色のラベルになります。

![CSSで見た目を整えた「ほんだな」](../../../assets/images/frontend-basics/06-css-basics.png)

### なにが起きたか

`.book` のように `.` で始まるセレクターは、「`book` クラスがついた要素」という意味です。

`.is-done .badge` のように空白で区切ると、「`is-done` クラスの要素の中にある、`badge` クラスの要素」という意味になります。同じ `.badge` でも、読んだ本の中にあるものだけ色を変えられます。

大きさの単位には、いくつか種類があります。

| 単位 | 意味 |
|---|---|
| `px` | 画面の点（ピクセル）の数 |
| `rem` | ページの基本の文字の大きさの何倍か。`2rem` なら2倍 |
| `em` | その要素の文字の大きさの何倍か |
| `%` | 親の要素の大きさに対する割合 |

文字の大きさには `rem` を使うのがおすすめです。利用者がブラウザの設定で文字を大きくしたとき、それに合わせて大きくなります。

## 5. 余白と枠線（ボックスモデル）

カードの見た目を作るときに使った `padding`、`border`、`margin` は、CSS で一番よく使うプロパティです。

すべての要素は、次のような4重の箱として扱われます。これを「ボックスモデル」と呼びます。

```
┌──────────────── margin（外側の余白）────────────────┐
│  ┌───────────── border（枠線）──────────────────┐  │
│  │  ┌────────── padding（内側の余白）──────────┐  │  │
│  │  │                                        │  │  │
│  │  │          content（中身）               │  │  │
│  │  │                                        │  │  │
│  │  └────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────┘
```

| プロパティ | 意味 |
|---|---|
| `padding` | 枠線の内側の余白。背景色がつく |
| `border` | 枠線。`1px solid 色` は「太さ1px の実線」 |
| `margin` | 枠線の外側の余白。ほかの要素との間をあける |

`padding: 16px 20px;` のように値を2つ書くと「上下 16px、左右 20px」、`margin: 0 auto;` は「上下 0、左右は自動」という意味です。左右を `auto` にすると、要素が左右の真ん中に置かれます。`.container` は、この仕組みで中身を画面の真ん中に寄せています。

`box-sizing: border-box;` を指定すると、`width`（幅）に `padding` と `border` も含めて計算されるようになります。指定しないと、`width: 200px` の要素に `padding` をつけたとき、幅が 200px より大きくなってしまいます。ほとんどのサイトで、最初に全要素にこの指定をしています。

開発者ツールの「Elements」タブで要素を選ぶと、右側（または下側）に、その要素のボックスモデルの図が表示されます。実際の数値を確かめてみましょう。

## 6. ボタン・フォーム・表

### やること

`style.css` の最後に、残りの部分の見た目を書き足します。

```css title="work/style.css"
/* --- ボタン --- */
.button {
  padding: 8px 20px;
  border: 2px solid var(--color-primary);
  border-radius: 999px;
  background-color: var(--color-primary);
  color: #ffffff;
  font-size: 1rem;
  cursor: pointer;
}

.button-ghost {
  background-color: transparent;
  color: var(--color-primary);
}

.site-header .button-ghost {
  border-color: #ffffff;
  color: #ffffff;
}

/* --- フォーム --- */
.book-form {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  padding: 20px;
}

.field label,
.field legend {
  font-weight: bold;
  font-size: 0.9rem;
}

input[type="text"],
input[type="number"],
input[type="date"],
textarea {
  display: block;
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  font: inherit;
}

fieldset {
  border: none;
  padding: 0;
}

/* --- 表 --- */
.stats-table {
  border-collapse: collapse;
  background-color: var(--color-surface);
}

.stats-table th,
.stats-table td {
  border: 1px solid var(--color-border);
  padding: 8px 24px;
}

.stats-table caption {
  text-align: left;
  color: var(--color-muted);
  margin-bottom: 4px;
}

/* --- ポップオーバー（使い方） --- */
.help {
  border: none;
  border-radius: var(--radius);
  padding: 24px;
  max-width: 360px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.25);
}

/* --- フッター --- */
.site-footer {
  padding: 24px 0;
  color: var(--color-muted);
  border-top: 1px solid var(--color-border);
}
```

### 結果

ボタンが角の丸い形になり、入力欄が横幅いっぱいに広がります。表に線がつき、「使い方」の小窓に影がつきます。

### なにが起きたか

ボタンは、`button` クラスで共通の形を作り、`button-ghost` クラスを足すと「中が透明な、線だけのボタン」になるようにしました。このように、基本のクラスに、変化をつけるクラスを組み合わせる作り方はよく使われます。

`input[type="text"]` は「`type` 属性が `text` の `<input>` 要素」という意味のセレクターです。属性の値で要素を選べます。

`,` でセレクターを区切ると、「どれか1つに当てはまる要素すべて」に同じ指定をまとめて書けます。

`font: inherit;` は「文字の指定を親から受け継ぐ」という意味です。入力欄やボタンは、ブラウザが独自の文字の設定を持っているので、ページの文字に合わせるためにこう書きます。

`border-radius: 999px;` のように大きな値を指定すると、角がすっかり丸くなり、両端が半円の形になります。

## この章のまとめ

- CSS は「セレクター { プロパティ: 値; }」の形で書きます
- 要素にクラスをつけて、クラスで見た目を指定するのが基本です
- 色などの値は CSS 変数にまとめておくと、あとから変えやすくなります
- すべての要素は、中身・padding・border・margin の4重の箱（ボックスモデル）です

まだ、カードはたてに1列に並んでいるだけです。次の章では、レイアウトを整えます。
