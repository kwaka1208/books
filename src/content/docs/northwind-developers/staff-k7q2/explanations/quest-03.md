---
title: "Quest 3: The Strict Server の解説"
pagefind: false
sidebar: {"label": "03 The Strict Server"}
---


## このクエストで身につけたこと


知らないコマンドでも、--help を読めば使い方がわかります。


## ステージごとの解説

- ステージ 1（quiet）：--log の行に (default: quiet) とあります。選ばなかったときに使われる値が「default（既定値）」です。
- ステージ 2（launch）：全体の help には出ない --approved-by が、deploy --help にだけありました。<br>サブコマンド（git commit などの commit の部分）ごとに、別の help があります。承認したのは初日に会った Misaki でした。
- ステージ 3（checkpoint）：git log --author=Daiki --grep=backup で、50件の中から1件に絞れました。<br>git log -h は短い一覧です。全部の option は git log --help か、Web のドキュメントにあります。

## 覚えておきたい言葉


usage（使い方の書式） / [ ]（省略できる） / {a,b}（どれか1つ） / required（必須）


mutually exclusive（同時に使えない） / default（既定値）


## 実際の開発では


新しいツールに出会ったら、まず --help。サブコマンドがあれば、そのサブコマンドの --help も見ましょう。
