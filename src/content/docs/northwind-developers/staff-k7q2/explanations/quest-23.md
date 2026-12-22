---
title: "Quest 23: The Spec Room の解説"
pagefind: false
sidebar: {"label": "23 The Spec Room"}
---


## このクエストで身につけたこと


仕様書のキーワード（MUST・MUST NOT・SHOULD・MAY）の強さを読み分けて、実装とデータを確かめました。


## ステージごとの解説

- ステージ 1（kaito 9）：Kaito の案は価格を書いていました。ルール9は「MUST NOT contain prices」。仕様違反です。<br>Daiki の案は最後の END がありませんが、ルール7は SHOULD。推奨を守っていないだけで、違反ではありません。<br>Haruka の案はコメントを入れていますが、ルール8で MAY（してもよい）。問題ありません。
- ステージ 2（N0107）：COUNT が 0。ルール4は「1 から 20」なので違反です。N0106 の 20 はちょうど境界で OK。<br>N0105 の SALAD（大文字）は SHOULD だけ。コメント行（#）は読み飛ばします。
- ステージ 3（keystone）：自分でファイルを作りました。SHOULD を守らないと warning、MUST を破ると ERROR。強さの違いを体で感じられたと思います。

## 覚えておきたい言葉


MUST / MUST NOT / SHOULD / SHOULD NOT / MAY（RFC 2119）


in this form（この形で） / from 1 to 20（1 から 20 まで） / Readers MUST ignore them.（読む側は無視しなければならない）


## 実際の開発では


インターネットの仕組み（HTTP やメール）の仕様も、すべてこの書き方です。大文字の MUST を見たら、背筋を伸ばしましょう。


次の回では、あなたが仕様を書く側です。
