---
title: "Quest 15: Sprint Review I の解説"
pagefind: false
sidebar: {"label": "15 Sprint Review I"}
---


## このクエストで身につけたこと


これまでに読んだ英文を組み合わせて、本番前夜のトラブルを解決しました。


## ステージごとの解説

- ステージ 1（sprout）：まず --help。--env は required（必須）で、{staging,beta} のどちらかです。<br>--env beta で起動すると JSON のエラー。line 8 と出ますが、本当の原因は 7 行目の ] の後のカンマ抜けでした（Quest 1）。
- ステージ 2（harvest）：エラーに「Did you mean: 'fetch_menu'?」と出ます。Python 自身もヒントをくれます。<br>kitchen は 3.0。3.0 のドキュメントでは、fetch_menu() は dict ではなく list を返すので .items() は不要です（Quest 5）。<br>フォーラムの採用回答は 2.x 向けで、コメントに注意書きがありました（Quest 9）。
- ステージ 3（orchard）：Issue #63 に「PR #61 のマージ後から」とあります（Quest 7）。<br>PR #61 の diff を見ると、コメントは「10% (0.1)」なのにコードは 0.01（Quest 11・13）。<br>「refactor（動きは変えない）」と書かれた PR が、実は値を変えていました。

## 覚えておきたい言葉


required（必須） / Did you mean ...?（〜のことですか？） / Removed in version 3.0（3.0 で削除）


It started after PR #61 was merged.（PR #61 のマージ後に始まった）


## 実際の開発では


大きなトラブルも、分けてみれば小さな問題の集まりです。「一つずつ」が一番の近道です。
