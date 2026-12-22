---
title: "Quest 12: The Docstring Desk"
pagefind: false
sidebar: {"label": "12 The Docstring Desk"}
---

- 回：第7回（コードコメント）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-12/](https://github.com/kwaka1208/quests-template/tree/main/quest-12)

`menu.py` の関数はちゃんと動く。でも、docstring が1つもない。「先週、docstring に助けられたよね。今度は助ける側」。

## このクエストで経験できること

- 関数の docstring を英語で書く
- 1行目を、動詞の原形で始める短い要約にする
- Args・Returns・Raises を、実際のコード（どんな引数があるか、値を返すか、`raise` するか）に合わせて書く

前のクエスト（Quest 11）で読んだ docstring を、今度は書く側に回ります。

## 進め方

1. Python の対話モードで `total_price()`・`find_item()`・`print_menu()` を試す
2. ステージ1：3つの関数それぞれに、docstring の1行目だけを書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：コードをよく読み、必要な関数に Args・Returns・Raises の節を書き足す。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

`menu.py` には docstring だけを書き足し、コードは変えません。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-12/README.md)：「docstring の書き方」（1行目・節）
- [menu.py](https://github.com/kwaka1208/quests-template/blob/main/quest-12/menu.py)：docstring を書く関数

外のサイト：なし（Quest 11 の `lunch_points.py` の docstring が、書き方の見本になる）
