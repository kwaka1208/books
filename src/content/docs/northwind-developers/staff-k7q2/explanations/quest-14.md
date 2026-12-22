---
title: "Quest 14: The Proposal の解説"
pagefind: false
sidebar: {"label": "14 The Proposal"}
---


## このクエストで身につけたこと


レビューする人が読みやすい Pull Request を書きました。


## ステージごとの解説

- ステージ 1（banner）：タイトルは type: subject。バグ修正なので fix です。<br>動詞の原形・小文字で始め、ピリオドは付けません。コミットメッセージと同じルールです。
- ステージ 2（blueprint）：Summary に「何を、なぜ」、Changes にファイルごとの変更、How to test に試し方。<br>Closes #52 と書くと、マージしたときに Issue が自動で閉じます。<br>Changes には diff にあるファイルを全部、diff にないファイルは書かない。Quest 13 でレビューする側が確かめていたことです。
- ステージ 3（debut）：現場に Issue を立て、fork でブランチを作り、元のリポジトリへ本物の PR を出しました。<br>fork → ブランチ → PR → レビュー → マージ。これが、世界中のオープンソースで毎日行われている流れです。<br>次の回に班の人がレビューし、そのあとマージされます。

## ポイントの謎、解決！


round() は 2.5 を偶数の 2 に丸めます。そこで math.floor(price * 0.5 + 0.5) で「半分は切り上げ」にしました。


次の回では、この PR にレビューが付きます。


## 覚えておきたい言葉


Closes #52 / Summary（概要） / How to test（試し方） / Compare & pull request / fork / upstream / base repository


round half up（半分を切り上げる）


## 実際の開発では


よい PR は小さく、説明がていねいです。「レビューする人が5分でわかるか」を考えて書きましょう。
