---
title: "Quest 7: The Support Desk の解説"
pagefind: false
sidebar: {"label": "07 The Support Desk"}
---


## このクエストで身につけたこと


長い Issue のスレッドから、メンテナー（管理者）の発言をもとに結論を見つけました。


## ステージごとの解説

- ステージ 1（2.3.1）：修正が入るのは次のパッチリリース 2.3.1。2.3.0（利用者の勘違い）と 2.4.0（次の機能追加版）は違います。
- ステージ 2（paper）：NOTES_UNICODE は「実在しない設定」とメンテナーが否定していました。<br>本当の回避策（workaround）は NOTES_ENCODING=utf-8 です。スレッドの提案は、正しいとは限りません。
- ステージ 3（lamp）：issues/ の5件をラベルと状態で絞り込みました。open で bug、しかも duplicate ではないのは #304 だけ。<br>その Steps to reproduce（再現手順）どおりに実行すると、エラーにコードが出ました。

## 覚えておきたい言葉


+1（私も同じ） / workaround（当面の回避策） / steps to reproduce（再現手順）


duplicate（重複） / Closing in favor of #12（#12 に引き継いで閉じます） / fixed in ...（〜で修正）


## 実際の開発では


スレッドを全部読む時間はありません。ラベル、状態、メンテナーの発言を先に見ましょう。
