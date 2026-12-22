---
title: "Quest 5: The Docs Room の解説"
pagefind: false
sidebar: {"label": "05 The Docs Room"}
---


## このクエストで身につけたこと


公式ドキュメントで調べ、自分が使っている「版（バージョン）」のページを読むことを覚えました。


## ステージごとの解説

- ステージ 1（3.8）：math.isqrt() の説明の最後に「Added in version 3.8」とあります。3.8 より前の Python にはありません。
- ステージ 2（ember）：find_person.py は古い版（1.4）向けでした。まず自分の版（2.1）を確かめ、v2 のドキュメントで直します。<br>「Moving from 1.x」の表に、名前の変わった関数（load → open_book、search → find、note → note()）がまとめてありました。
- ステージ 3（canvas）：old.book の1行目は PHONEBOOK 1。古い形式のファイルです。<br>FAQ のとおり open_book("old.book", format=1) と書けば読めました。format は keyword-only（名前を付けて渡す）引数です。

## 覚えておきたい言葉


Added in version X（X で追加） / Changed in version X（X で変更） / Deprecated since X（X から非推奨）


Removed（削除された） / optional（省略できる） / Raises（このエラーが起きる）


## 実際の開発では


ネットで見つけたコードが動かないとき、まず疑うのは「版の違い」です。自分の版のドキュメントを読みましょう。
