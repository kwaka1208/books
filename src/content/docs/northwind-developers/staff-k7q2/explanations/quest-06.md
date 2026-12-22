---
title: "Quest 6: The Docs Writer の解説"
pagefind: false
sidebar: {"label": "06 The Docs Writer"}
---


## このクエストで身につけたこと


関数の説明ページを、決まった見出し（Parameters / Returns / Example）で書きました。


## ステージごとの解説

- ステージ 1（headline）：1行目の要約、引数ごとの説明（既定値は Default: ...）、戻り値を書きました。
- ステージ 2（sample）：Example の >>> の例が本当に動くかを、doctest で確かめました。<br>出力は予想で書かず、実際に実行してコピーします。2 と 2.0 は別物です。

## 覚えておきたい言葉


Parameters（引数） / Returns（戻り値） / Example（例） / Default（既定値）


the number of ...（〜の数） / in hours（時間単位で）


## 実際の開発では


「動く例」は、どんな長い説明よりも役に立ちます。そして例が古くなっていないか、テストで確かめ続けます。
