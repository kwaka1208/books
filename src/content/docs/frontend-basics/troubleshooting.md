---
title: "第24章 付録：困ったときは"
sidebar:
  order: 24
---

うまく動かないときに確かめることを、まとめました。

## まず確かめること

1. **ファイルを保存したか**：VS Code のタブのファイル名の横に白い丸（●）があるときは、保存されていません。Ctrl + S（Mac は Command + S）で保存します
2. **ページを読み込み直したか**：ブラウザで F5 キー（Mac は Command + R）を押します
3. **開いているページは正しいか**：アドレス欄が `.../work/` になっているか確かめます。`steps/` の見本を開いたまま、`work` を書き換えていることがあります
4. **コンソールにエラーが出ていないか**：開発者ツールの「Console」タブを開き、赤い文字が出ていないか確かめます
5. **見本と見比べたか**：`steps/` の同じ章の見本と、ファイルの中身を見比べます。VS Code では、2つのファイルを選んで右クリックし、「選択項目の比較」を選ぶと、ちがう行に色がつきます

## ページが表示されない

| 症状 | 原因と対処 |
|---|---|
| 「ファイルが見つかりません」と表示される | ファイル名か場所がちがいます。`work/index.html` になっているか確かめます |
| 「このサイトにアクセスできません」と表示される | 教材サーバーが止まっています。ターミナルで `npm start` を実行します。Codespaces の場合は、止まった Codespace を開き直すと、自動で起動します |
| 文字化けする | `<head>` に `<meta charset="UTF-8">` があるか確かめます |

## CSS が効かない

| 症状 | 原因と対処 |
|---|---|
| まったく効かない | `<link rel="stylesheet" href="style.css">` のファイル名と、実際のファイル名が同じか確かめます |
| 一部だけ効かない | 開発者ツールの「Elements」タブで要素を選び、「Styles」を見ます。線が引かれていれば、別の指定に負けています（第9章）。指定自体が出てこなければ、セレクターかクラス名がまちがっています |
| `{` や `}` のあとが全部効かない | `{ }` の数が合っていないか、`;` が抜けています。VS Code で、効かなくなった行の少し上を確かめます |
| 色が変わらない | `var(--color-primary)` の変数名に打ちまちがいがないか確かめます |

## JavaScript が動かない

まず、開発者ツールの「Console」タブのエラーを読みます。エラーの右側に表示されるファイル名と行番号を押すと、エラーが起きた場所が表示されます。

| エラーの例 | 意味と対処 |
|---|---|
| `Uncaught ReferenceError: xxx is not defined` | `xxx` という名前が見つからない。打ちまちがいか、作る前に使っています |
| `Uncaught TypeError: Cannot read properties of null (reading 'addEventListener')` | `querySelector` で要素が見つからず、`null` になっています。セレクターの名前と、HTML の `id` や `class` が合っているか確かめます。`<script>` に `defer` がついているかも確かめます |
| `Uncaught SyntaxError: Unexpected token` | 書き方のまちがい。カッコ `( )`、`{ }`、`[ ]` の数が合っているか、`` ` `` や `"` の閉じ忘れがないか確かめます |
| `Uncaught SyntaxError: Cannot use import statement outside a module` | `import` を使うファイルを、`type="module"` なしで読み込んでいます（第19章） |
| `The requested module './xxx.js' does not provide an export named 'yyy'` | `xxx.js` の `yyy` に `export` がついていないか、名前がちがいます（第19章） |
| `Failed to load resource: the server responded with a status of 404` | ファイルが見つかりません。`src` や `fetch` に書いたファイル名と場所を確かめます |
| `Access to fetch at 'file:///...' has been blocked by CORS policy` | HTML ファイルをダブルクリックで開いています。教材サーバー経由（`http://localhost:8080/...`）で開きます（第2章） |

エラーが出ないのに動かないときは、処理の途中に `console.log` を書いて、どこまで実行されているか、変数に何が入っているかを確かめます。

```js
form.addEventListener("submit", (event) => {
  console.log("submit が起きた"); // ここが表示されなければ、処理が登録されていない
  event.preventDefault();
  const title = titleInput.value;
  console.log("title:", title); // 値が思ったとおりか確かめる
  // ...
});
```

## データまわり

| 症状 | 原因と対処 |
|---|---|
| 本が二重に表示される・おかしなデータが残っている | 保存されたデータが壊れています。「このページについて」の「最初のデータに戻す」を押します |
| 「最初のデータに戻す」ボタンがない章で、保存データを消したい | 開発者ツールの「Application」タブ →「Local Storage」→ `http://localhost:8080` を選び、`hondana-books` を右クリックして削除します |
| `books.json` を書き換えても反映されない | ブラウザに保存されたデータが優先されます（第18章）。「最初のデータに戻す」を押します |
| 「データを読み込めませんでした（404）」 | `data/books.json` の場所かファイル名がちがいます |
| JSON を書き換えたらエラーになった | JSON は書き方が厳しい形式です。最後の項目のあとの `,`、`'` の使用、コメントがないか確かめます（第18章） |

## Codespaces

| 症状 | 対処 |
|---|---|
| ブラウザのタブが開かない | ターミナルの横の「ポート」タブで、「教材サーバー（8080）」の地球儀のアイコンを押します |
| 「ポート」タブに何もない | ターミナルで `npm start` を実行します |
| しばらくぶりに開いたら動かない | Codespace が止まっていた可能性があります。ページを読み込み直すか、GitHub の自分のリポジトリから Codespace を開き直します |
| 無料の時間を使い切りそう | 使わないときは、GitHub の Codespaces の一覧から、Codespace を止めておきます |

## それでも解決しないとき

完成見本 `steps/` の同じ章のファイルを `work/` にコピーして、そこから続けてください。見本は、各章の終わりの状態になっています。

本の内容のまちがいや、わかりにくいところがあれば、教材のリポジトリの Issues からお知らせください。

https://github.com/kwaka1208/frontend-basics/issues
