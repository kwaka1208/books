---
title: "Quest 4: The Clear Help"
pagefind: false
sidebar: {"label": "04 The Clear Help"}
---

- 回：第3回（`--help`）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-04/](https://github.com/kwaka1208/quests-template/tree/main/quest-04)

Daiki が作った日報ツール `report.py` は、オプションは並んでいるのに説明が1語もない。「help がないツールは、作った本人しか使えない」。

## このクエストで経験できること

- argparse の慣習に沿って、オプションの help を英語で書く（小文字で始め、最後にピリオドをつけない など）
- help を想像で書かず、ツールを動かして確かめてから書く
- `%(default)s` で既定値を表示する
- ツール全体の説明（`description`）を1文で書く

前のクエスト（Quest 3）で読んだ help を、今度は書く側に回ります。

## 進め方

1. `python report.py sales` と `python report.py --help` で、ツールと今の help を見る
2. ステージ1：`build_parser()` の中の空の `help=""` を1つずつ埋める。役目がわからないオプションは、ほかのオプション（`--save` など）と組み合わせて試す。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：既定値のあるオプションに `%(default)s` を入れ、`description` を1文で書く。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

編集するのは `help=""` と `description=""` の中の文だけです。名前・既定値・ほかのコードは変えません。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-04/README.md)：「help の文の書き方」「既定値を表示する」「description」
- [report.py](https://github.com/kwaka1208/quests-template/blob/main/quest-04/report.py)：日報ツール（help を書く）

外のサイト：なし
