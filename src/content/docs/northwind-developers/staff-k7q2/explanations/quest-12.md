---
title: "Quest 12: The Docstring Desk の解説"
pagefind: false
sidebar: {"label": "12 The Docstring Desk"}
---


## このクエストで身につけたこと


関数の docstring を、読む人の役に立つ形で書きました。


## ステージごとの解説

- ステージ 1（summary）：1行目は動詞の原形で始める短い要約です（Return ... / Print ...）。<br>「Returns」「This function returns」ではなく、命令の形で書くのが Python の習慣です。
- ステージ 2（signature）：Args・Returns・Raises を、実際のコードに合わせて書きました。<br>find_item() は KeyError を raise するので Raises が必要。print_menu() は何も返さないので Returns は不要です。<br>「必要なものだけを、正しく」書くのがポイントです。

## 覚えておきたい言葉


Return ...（〜を返す） / If ...（〜のとき） / The number of ...（〜の数） / Default is ...（既定値は〜）


## 実際の開発では


docstring は、半年後の自分へのメッセージでもあります。書いたら、Quest 11 のように pydoc で読み返してみましょう。
