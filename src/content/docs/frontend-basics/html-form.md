---
title: "第4章 作品づくり：HTMLだけで動くパーツを足す"
sidebar:
  order: 4
---

HTML は「意味を伝える言葉」ですが、実は HTML だけで動く部品もいくつかあります。この章では、開け閉めできるメモ、入力フォーム、表、小窓（ポップオーバー）を「ほんだな」に足していきます。JavaScript は1行も書きません。

この章の完成見本：`steps/04-html-form/`

## 1. 開け閉めできるメモ

### やること

「吾輩は猫である」の `<article>` の最後に、次の部分を書き足します。

```html title="work/index.html"
      <article>
        <img src="images/book-open.svg" alt="" width="40" height="40">
        <h3>吾輩は猫である</h3>
        <p>夏目漱石</p>
        <p>読んだ ★★★★☆</p>
        <details>
          <summary>メモを見る</summary>
          <p>猫の目から見た人間たちが、まじめなのにどこかおかしい。</p>
        </details>
      </article>
```

「銀河鉄道の夜」にも、同じように書き足します。メモの文は「夜空を走る列車の場面が、とにかくきれい。」にします。

### 結果

「▶ メモを見る」と表示され、押すとメモが開きます。もう一度押すと閉じます。

### なにが起きたか

`<details>` は、開け閉めできる部分を作る要素です。`<summary>` に書いた文字が常に表示され、それ以外の中身は開いたときだけ表示されます。

よくある質問の「Q&A」や、長い説明の「続きを読む」など、いろいろな場面で使えます。

## 2. 本を追加するフォーム

次に、本を追加するための入力フォームを作ります。

### やること

1. 「本の一覧」の `<section>` のあとに、新しい `<section>` を書き足します

```html title="work/index.html"
    <section id="add">
      <h2>本を追加</h2>
      <form action="#add">
        <p>
          <label for="title">タイトル（必須）</label><br>
          <input id="title" name="title" type="text" required maxlength="50" placeholder="例：坊っちゃん">
        </p>
        <p>
          <label for="author">著者</label><br>
          <input id="author" name="author" type="text" list="author-list" placeholder="例：夏目漱石">
          <datalist id="author-list">
            <option value="夏目漱石"></option>
            <option value="宮沢賢治"></option>
            <option value="太宰治"></option>
            <option value="芥川龍之介"></option>
          </datalist>
        </p>
        <fieldset>
          <legend>状態</legend>
          <label><input type="radio" name="status" value="want" checked> 読みたい</label>
          <label><input type="radio" name="status" value="done"> 読んだ</label>
        </fieldset>
        <p>
          <label for="rating">評価（1〜5）</label><br>
          <input id="rating" name="rating" type="number" min="1" max="5" value="3">
        </p>
        <p>
          <label for="finished">読み終えた日</label><br>
          <input id="finished" name="finished" type="date">
        </p>
        <p>
          <label for="memo">メモ</label><br>
          <textarea id="memo" name="memo" rows="3" maxlength="200"></textarea>
        </p>
        <p>
          <button type="submit">追加する</button>
          <button type="reset">入力を消す</button>
        </p>
      </form>
    </section>
```

2. ヘッダーの `<nav>` の中に、「本を追加」へのリンクを足します

```html title="work/index.html"
        <li><a href="#list">本の一覧</a></li>
        <li><a href="#add">本を追加</a></li>
        <li><a href="#about">このページについて</a></li>
```

### 結果

入力欄が並んだフォームが表示されます。いろいろ試してみましょう。

- タイトルを空のまま「追加する」を押すと、「このフィールドを入力してください」のような注意が出ます
- 著者の欄をクリックすると、候補の一覧が出ます
- 評価の欄に「9」と入れて「追加する」を押すと、「5以下の値を入力してください」のような注意が出ます
- 読み終えた日の欄では、カレンダーから日付を選べます
- 「入力を消す」を押すと、入力した内容が最初の状態に戻ります

![入力のまちがいをブラウザが教えてくれる](../../../assets/images/frontend-basics/04-validation.png)

正しく入力して「追加する」を押すと、ページが読み込み直され、アドレス欄の URL の後ろに `?title=...&author=...` のように入力した内容がつきます。

### なにが起きたか

`<form>` は、入力された内容をどこかへ送るための要素です。本来は、`action` 属性に書いた送り先（サーバー）へ入力内容を送ります。今回は送り先のサーバーがないので、同じページに入力内容がつくだけです。本が一覧に増えることはありません。

入力欄は `<input>` 要素で作り、`type` 属性で種類を変えます。

| type | 入力欄の種類 |
|---|---|
| `text` | 1行の文字 |
| `number` | 数（上下の矢印で増減できる） |
| `date` | 日付（カレンダーで選べる） |
| `radio` | 選択肢から1つ選ぶ。`name` が同じものが1つのグループになる |

入力のルールも、属性で指定できます。

| 属性 | 意味 |
|---|---|
| `required` | 入力が必須 |
| `maxlength` | 入力できる最大の文字数 |
| `min` / `max` | 数の最小値と最大値 |
| `placeholder` | 入力欄が空のときに薄く出る例 |
| `checked` | 最初から選ばれている（ラジオボタン） |
| `list` | `<datalist>` の候補を表示する |

`<label>` は入力欄の名前です。`for` 属性に入力欄の `id` を書くと、名前の文字を押したときにも入力欄が選ばれます。ラジオボタンのように `<label>` の中に `<input>` を入れても、同じ効果があります。

`<fieldset>` と `<legend>` は、関係のある入力欄をひとまとまりにして、名前をつける要素です。

このように、入力のチェック（バリデーション）はある程度まで HTML だけでできます。ただし、送られる前に画面の一部を書き換えたり、入力された本を一覧に加えたりすることは、HTML だけではできません。それには JavaScript が必要です（第12章・第13章）。

## 3. 表を作る

### やること

「本を追加」の `<section>` のあとに、読んだ本の数を表にした `<section>` を書き足します。ヘッダーの `<nav>` にも `<li><a href="#stats">記録</a></li>` を足しておきます。

```html title="work/index.html"
    <section id="stats">
      <h2>記録</h2>
      <table>
        <caption>今年読んだ本の数</caption>
        <thead>
          <tr><th scope="col">月</th><th scope="col">冊数</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">1月</th><td>2</td></tr>
          <tr><th scope="row">2月</th><td>1</td></tr>
          <tr><th scope="row">3月</th><td>3</td></tr>
        </tbody>
      </table>
    </section>
```

### 結果

「月」と「冊数」の2列の表が表示されます。まだ線はありません。

### なにが起きたか

| 要素 | 意味 |
|---|---|
| `<table>` | 表全体 |
| `<caption>` | 表の名前 |
| `<thead>` / `<tbody>` | 見出しの行のまとまり / 中身の行のまとまり |
| `<tr>` | 1行 |
| `<th>` | 見出しのセル。`scope` でその列（col）や行（row）の見出しであることを示す |
| `<td>` | データのセル |

表は、行と列で整理された情報を示すときだけに使います。昔はページのレイアウト（配置）のために表を使うこともありましたが、今はレイアウトは CSS で行います（第7章）。

## 4. 使い方の小窓（ポップオーバー）

### やること

`<header>` の `</nav>` のあとに、次の部分を書き足します。

```html title="work/index.html"
    </nav>
    <button type="button" popovertarget="help">使い方</button>
    <div id="help" popover>
      <h2>使い方</h2>
      <p>読みたい本や読んだ本を「本を追加」から登録します。</p>
      <p>外側をクリックするか Esc キーで閉じます。</p>
    </div>
  </header>
```

### 結果

「使い方」ボタンが表示され、押すと画面の真ん中に小窓が開きます。小窓の外側をクリックするか、Esc キーを押すと閉じます。

### なにが起きたか

`popover` 属性をつけた要素は、ふだんは隠れていて、`popovertarget` 属性でその要素の `id` を指定したボタンを押すと表示されます。2024年ごろから主要なブラウザで使えるようになった、比較的新しい機能です。

以前は、このような小窓を出すには JavaScript が必要でした。このように、昔は JavaScript でしかできなかったことが、HTML や CSS だけでできるようになることがよくあります。

`<div>` は、特別な意味を持たない「ただの箱」です。意味のある要素（`<section>` や `<article>` など）がふさわしくないときに使います。

`<button type="button">` の `type="button"` は、「フォームを送信しないただのボタン」という意味です。フォームの中では、`type` を書かないボタンは送信ボタン（`type="submit"`）として扱われるので、ボタンには `type` を書くくせをつけておきましょう。

## この章のまとめ

- `<details>` で開け閉め、`popover` で小窓が、HTML だけで作れます
- フォームの入力欄の種類や入力ルールは、属性で指定できます
- 入力内容を画面に反映したり、項目を増やしたりするには JavaScript が必要です

次の章では、ここまでに出てきた HTML の考え方を整理します。
