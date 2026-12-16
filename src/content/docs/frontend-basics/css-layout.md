---
title: "第7章 作品づくり：レイアウトとレスポンシブ"
sidebar:
  order: 7
---

この章では、要素を横に並べたり、タイル状に並べたりする「レイアウト」を作ります。さらに、スマートフォンのようなせまい画面でも見やすくなるようにします。

この章の完成見本：`steps/07-css-layout/`

## 1. ヘッダーを横に並べる（Flexbox）

### やること

`style.css` の最後に、次の内容を書き足します。

```css title="work/style.css"
/* --- ヘッダーの中身を横に並べる（Flexbox） --- */
.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.site-nav ul {
  display: flex;
  gap: 20px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.site-nav a {
  text-decoration: none;
}
```

### 結果

ヘッダーの中で、左にサイト名、真ん中にリンク、右に「使い方」ボタンが横一列に並びます。リンクの点と下線が消えます。

### なにが起きたか

`display: flex;` を指定した要素は「Flexbox（フレックスボックス）」になり、すぐ内側の子要素を横一列に並べます。

| プロパティ | 意味 |
|---|---|
| `display: flex` | 子要素を横（または縦）一列に並べる |
| `align-items: center` | 並べた方向と直角の向き（今は縦）で、真ん中にそろえる |
| `justify-content: space-between` | 並べた方向（今は横）で、両端に寄せて間を均等にあける |
| `gap: 16px` | 子要素どうしの間を 16px あける |

Flexbox は「一列に並べる」のが得意です。ヘッダーのナビゲーション、ボタンの並び、アイコンと文字の組み合わせなど、ほとんどの横並びは Flexbox で作れます。

`list-style: none;` は箇条書きの点を消す指定、`text-decoration: none;` はリンクの下線を消す指定です。

## 2. 本をタイル状に並べる（Grid）

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- 本のカードをタイル状に並べる（Grid） --- */
.book-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 16px;
}

.book {
  margin-bottom: 0; /* すき間は gap にまかせる */
  display: flex;
  flex-direction: column;
}
```

### 結果

本のカードが横に3枚並びます。ブラウザの幅をせまくしていくと、2枚、1枚と、入る枚数に合わせて並びが変わります。

### なにが起きたか

`display: grid;` を指定した要素は「Grid（グリッド）」になり、子要素を縦横のマス目に並べます。

`grid-template-columns` は、列（たての並び）の作り方を決めるプロパティです。今回の指定を分解すると、次のような意味になります。

| 部分 | 意味 |
|---|---|
| `repeat(..., ...)` | 列をくり返し作る |
| `auto-fill` | 入るだけ列を作る |
| `minmax(240px, 1fr)` | 1列の幅は最小 240px。余った幅は均等に分ける |

`fr` は「残りの幅を分ける割合」を表す単位です。`1fr 1fr` なら半分ずつ、`2fr 1fr` なら2対1に分けます。

この1行だけで、「画面の幅に合わせて、入るだけカードを並べる」という動きが作れます。

`.book` には `display: flex; flex-direction: column;` を指定して、カードの中身をたてに並べています。`flex-direction: column` は、並べる方向をたてにする指定です。第11章で、ボタンをカードの一番下に寄せるために使います。

### Flexbox と Grid の使い分け

| | Flexbox | Grid |
|---|---|---|
| 得意なこと | 一列に並べる | 縦横のマス目に並べる |
| 向いている場所 | ヘッダー、ボタンの並び | カードの一覧、ページ全体の区割り |

迷ったら、「一方向だけ並べたいなら Flexbox、縦横の両方をそろえたいなら Grid」と考えてください。

## 3. フォームを2列にする

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- フォームを2列にする（Grid） --- */
.book-form {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 24px;
}

.field {
  margin: 0;
}

.field-wide,
.form-actions {
  grid-column: 1 / -1; /* 左端から右端まで */
}

.form-actions {
  display: flex;
  gap: 12px;
}
```

### 結果

フォームの入力欄が2列に並びます。メモの欄とボタンの行だけは、横幅いっぱいに広がります。

### なにが起きたか

`grid-template-columns: 1fr 1fr;` で、同じ幅の2列を作りました。

`grid-column: 1 / -1;` は、「1本目の線から、最後の線まで」の幅を使う、という意味です。Grid の列と列の間には見えない線があり、左端が1番、右端が -1 番です。

```
1番        2番        3番（= -1番）
|   1列目   |   2列目   |
|  タイトル  |   著者    |
|   状態    |   評価    |
|      メモ（1 / -1）     |
```

`gap: 8px 24px;` のように値を2つ書くと、「行の間 8px、列の間 24px」になります。

## 4. スマートフォンに対応する（レスポンシブ）

ブラウザの幅をせまくしてみると、ヘッダーの中身がぎゅうぎゅうになり、フォームの入力欄も細くなって使いにくくなります。

画面の幅に合わせてレイアウトを変えることを「レスポンシブデザイン」と呼びます。

### やること

続けて、次の内容を書き足します。

```css title="work/style.css"
/* --- 画面がせまいとき（スマートフォン）--- */
@media (max-width: 720px) {
  .header-inner {
    flex-direction: column;
    align-items: flex-start;
  }

  .site-nav ul {
    flex-wrap: wrap;
    gap: 8px 16px;
  }

  .book-form {
    grid-template-columns: 1fr;
  }
}
```

### 結果

ブラウザの幅を 720px 以下にすると、ヘッダーの中身がたてに並び、フォームが1列になります。

| パソコンの幅 | スマートフォンの幅 |
|---|---|
| ![パソコンの幅での表示](../../../assets/images/frontend-basics/07-css-layout.png) | ![スマートフォンの幅での表示](../../../assets/images/frontend-basics/07-mobile.png) |

### なにが起きたか

`@media (max-width: 720px) { ... }` は「メディアクエリ」と呼ばれる書き方で、「画面の幅が 720px 以下のときだけ、中の指定を使う」という意味です。

中では、すでに書いた指定の一部を上書きしています。

- `.header-inner` の並ぶ方向をたてに変え、左にそろえる
- `.site-nav ul` は、入りきらなければ折り返す（`flex-wrap: wrap`）
- `.book-form` は1列にする

本の一覧は、もともと `auto-fill` で幅に合わせて並びが変わるので、メディアクエリで指定し直す必要はありません。

:::note
スマートフォンでの見え方は、開発者ツールで確かめられます。開発者ツールの左上にある、スマートフォンとタブレットが重なったアイコン（デバイスツールバー）を押すと、画面の幅を自由に変えたり、機種を選んだりできます。
:::

第3章で `<head>` に書いた `<meta name="viewport" ...>` は、ここで効いてきます。この1行がないと、スマートフォンのブラウザはページをパソコンの幅で作ってから縮小して表示するので、メディアクエリが働きません。

## この章のまとめ

- 一列に並べるなら Flexbox（`display: flex`）
- 縦横のマス目に並べるなら Grid（`display: grid`）
- `repeat(auto-fill, minmax(...))` を使うと、幅に合わせて並びが自動で変わります
- メディアクエリ（`@media`）で、画面の幅によって指定を切り替えられます

次の章では、CSS だけで「ほんだな」に動きをつけます。
