---
title: "Quest 6: The Docs Writer"
pagefind: false
sidebar: {"label": "06 The Docs Writer"}
---

- 回：第4回（ドキュメント）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-06/](https://github.com/kwaka1208/quests-template/tree/main/quest-06)

配送チームが便利なツールを作ったのに、説明のページがなく、使い方を誰も知らない。Haruka に「きみが書いてくれないかな」と頼まれる。

## このクエストで経験できること

- 関数1つの説明ページを、決まった見出し（要約・Parameters・Returns・Example）の形で英語で書く
- 引数の単位や既定値を、コードとメモを読み、関数を試して確かめてから書く
- ページに載せた例が本当に動くことを確かめる（チェッカーが例を実際に実行して、出力と照らし合わせる）

前のクエスト（Quest 5）で読んだドキュメントを、今度は書く側に回ります。

## 進め方

1. Python の対話モードで `delivery_time()` を試す（`from delivery import delivery_time`）
2. ステージ1：`delivery_time.md` に、タイトルの下の要約（1文）、Parameters（引数1つごとに1項目。既定値は `Default: ...`）、Returns を書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：`## Example` の下に、動く例を2つ以上書く。出力は Python で実行したものをそのまま写す。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-06/README.md)：「よい関数のページには何が書いてあるか」と各見出しの書き方
- [delivery.py](https://github.com/kwaka1208/quests-template/blob/main/quest-06/delivery.py)：配送チームのツール
- [memo.md](https://github.com/kwaka1208/quests-template/blob/main/quest-06/memo.md)：配送チームからのメモ（引数の単位など）
- [delivery_time.md](https://github.com/kwaka1208/quests-template/blob/main/quest-06/delivery_time.md)：書くページ

外のサイト：なし（Quest 5 で読んだ Python や `phonebook` のドキュメントが、書き方の見本になる）
