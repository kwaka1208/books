---
title: "Quest 17: The Review Room"
pagefind: false
sidebar: {"label": "17 The Review Room"}
---

- 回：第10回（コードレビュー）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-17/](https://github.com/kwaka1208/quests-template/tree/main/quest-17)

「ポイントの謎」の修正の Pull Request #58 を出したら、レビューが3件、コメントがずらり。……こんなに直すの？ Misaki は「マージの前に必ず直すものは、ほんの少し。それを見分けよう」と言う。

## このクエストで経験できること

- コードレビューのコメント（英語）を読む
- レビューの3つの種類（Approve・Comment・Request changes）の違いを知る
- コメントの重さ（`nit`・`optional`・`question`・`blocking`）を読み分け、マージ前に必ず直すものだけを直す
- たくさんのコメントを仕分けて、どれから手をつけるかを決める（triage）

## 進め方

1. `review.md`（レビュー）と `points.py`（PR のコード）を読む
2. ステージ1：`triage.txt` に、レビューとコメントの仕分けを書き、`python triage.py` を実行する。合言葉を答える
3. ステージ2：マージ前に必ず直すコメントだけを `points.py` で直し、`python test_review.py` を実行する
4. ステージ3：時間が余ったので、Kaito の小さなコメント（nit）にも対応し、`python test_review.py --nit` を実行する
5. フラグを現場の Issue（**Submit a Flag**）で提出する

`triage.py`・`test_review.py` は編集しません。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-17/README.md)：「レビューの3つの種類」「コメントの重さ」
- [review.md](https://github.com/kwaka1208/quests-template/blob/main/quest-17/review.md)：あなたの PR へのレビュー
- [triage.txt](https://github.com/kwaka1208/quests-template/blob/main/quest-17/triage.txt)：仕分けを書く（ステージ1）
- [points.py](https://github.com/kwaka1208/quests-template/blob/main/quest-17/points.py)：直すコード（ステージ2・3）

外のサイト：なし
