---
title: "Quest 0: The First Day"
pagefind: false
sidebar: {"label": "00 The First Day"}
---

- 回：第1回（README）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-00/](https://github.com/kwaka1208/quests-template/tree/main/quest-00)

初出社の朝。受付の貼り紙に「オフィスの Wi-Fi を使えるのは、README を読める人だけです」とある。

## このクエストで経験できること

- README を頭から全部読まずに、見出し（Prerequisites、Usage、Troubleshooting、Maintainers など）を手がかりに必要な情報を探す
- 途中でわざと出るエラー（`BadgeError`）を、README の Troubleshooting を読んで自分で解決する
- 古い情報（Deprecated の見出しの下）と今の情報を見分ける
- クエストの進め方そのもの（`quest.py --stage N`、`--status`、現場の Issue でのフラグ提出）に慣れる

README の本体は英語で、README そのものが題材です。

## 進め方

1. `README.md` を開き、線から下の英語の README を読む。まず見出しを見て、必要な節を探す
2. ステージ1：`python quest.py --stage 1`。必要な Python の版を Prerequisites で探して答える
3. ステージ2：`python quest.py --stage 2` を実行すると `BadgeError` が出る。Troubleshooting のとおりに空のファイルを作って、もう一度実行する。答えは Maintainers の節にある
4. ステージ3：`python quest.py --stage 3`。Usage の Note に従って `docs/ARCHIVE.md` を開き、"Deprecated" で始まる見出しを読む。古い情報に惑わされずに今の合言葉を答える
5. 3つともクリアするとフラグが出る。元の現場の Issue の **Submit a Flag** で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-00/README.md)：クエストの README（題材）
- [docs/ARCHIVE.md](https://github.com/kwaka1208/quests-template/blob/main/quest-00/docs/ARCHIVE.md)：古い情報と今の情報が並ぶ記録（ステージ3）
- 現場の `CONTRIBUTING.md`・`LICENSE`（README の Maintainers・License の節からリンク。原本は templates/quests/）
- 現場のトップの README の "Getting started"（Codespaces の開き方。原本は [templates/quests/README.md](https://github.com/kwaka1208/quests-template/blob/main/README.md)）

外のサイト：なし
