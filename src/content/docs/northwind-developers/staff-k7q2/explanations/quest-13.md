---
title: "Quest 13: The Review Board の解説"
pagefind: false
sidebar: {"label": "13 The Review Board"}
---


## このクエストで身につけたこと


Pull Request の「説明文」と「差分（diff）」を照らし合わせて読みました。レビューの基本です。


## ステージごとの解説

- ステージ 1（tests/test_preorder.py）：説明文の Changes には tests/test_preorder.py とありますが、diff にはありません。<br>「テストを追加した」と書いて、入れ忘れています。説明文は人が書くので、間違いがあります。必ず diff で確かめます。
- ステージ 2（30）：settings.py の + の行に MAX_PREORDERS = 30 があります。MAX_ITEMS = 5 は先頭が空白の「変更なし」の行で、予約とは関係ありません。<br>ちなみに PICKUP_TIME は 12:30 に変わったのに、README には 12:00 が残っています。これもレビューで指摘したいポイントです。
- ステージ 3（birch）：git log -p で差分を見ると、「refactor」のコミットが MAX_PREORDERS を MAX_PREORDERS - 1 に変え、予約の上限を1つ減らしていました。<br>refactor は本来「動きを変えない整理」です。名前ではなく差分を読むことが大切です。「fix」のコミットは誤字を直しただけでした。

## 覚えておきたい言葉


Closes #48（マージされたら #48 を閉じる） / How to test（試し方） / refactor（動きを変えずに整理する）


removed / added（削除 / 追加） / I will review ...（〜をレビューします）


## 実際の開発では


レビューする人は「書いてあること」と「本当に変わったこと」を比べます。次の回では、あなたが PR を書く側です。
