---
title: "Quest 9: The Help Forum の解説"
pagefind: false
sidebar: {"label": "09 The Help Forum"}
---


## このクエストで身につけたこと


Q&A サイトの回答を、そのまま信じずに読み比べました。


## ステージごとの解説

- ステージ 1（beacon）：採用（Accepted）された回答は 2016 年のもので、Python 3.10 以降では動きません。<br>コメントの指摘どおり、得点の一番高い collections.abc の回答が正解でした。「採用」は、そのときその人に効いた、という意味です。
- ステージ 2（meteor）：エラーの種類で始まる行で検索すると、duplicate として閉じられた質問が見つかりました。<br>その回答（日付を消す）ではデータが消えます。リンク先の元の質問にある json.dumps(order, default=str) が正解でした。
- ステージ 3（prism）：得点 310 の lstrip() は間違いでした。lstrip は「接頭辞」ではなく「文字の集まり」を消します。<br>コメントの指摘を読めば気づけます。採用された回答か、Edit で追記された removeprefix() が正解でした。

## 覚えておきたい言葉


Accepted（採用） / Edit:（あとで追記） / as of Python 3.9（3.9 から） / does not work anymore（もう動かない）


This question already has an answer here（この質問には既に回答があります）


## 実際の開発では


回答をコピーする前に、日付、Python の版、コメントの3つを必ず見ましょう。
