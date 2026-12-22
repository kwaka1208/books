---
title: "Quest 21: The Postmortem Room"
pagefind: false
sidebar: {"label": "21 The Postmortem Room"}
---

- 回：第12回（技術ブログ）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-21/](https://github.com/kwaka1208/quests-template/tree/main/quest-21)

リリースの翌朝、v2.0 を本番に載せたら35分間、誰もランチを注文できなくなった。Daiki がポストモーテムを書き、Haruto は v2.0 の設計の判断についての devlog を書いていた。「これは、犯人探しじゃないよ」。

## このクエストで経験できること

- 開発者が書く長めの文章（ポストモーテムと技術記事）を読む
- ポストモーテムで、時系列（Timeline）・根本原因（Root cause）・再発防止策（Action items）を読み分ける。担当者（owner）が決まっていない項目に気づく
- 技術記事（devlog）で、冒頭の TL;DR と、選ばなかった案とその理由を読み取る
- 記事に書かれたチームの決定どおりに、古いスクリプトを直す
- 第15回の発表の準備にもなる

## 進め方

1. ステージ1：`postmortem.md` を読み、サーバーが起動しなかった原因の設定の古い名前を答える
2. ステージ2：Action items のうち、担当者がまだ決まっていない1つが、チームに何を送るものかを英単語1語で答える
3. ステージ3：`devlog.md` を読み、チームが決めたやり方で `receipt.py` を直して `python receipt.py` を実行する。合言葉を答える
4. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-21/README.md)：「ポストモーテムの読み方」「devlog の読み方」
- [postmortem.md](https://github.com/kwaka1208/quests-template/blob/main/quest-21/postmortem.md)：Daiki のポストモーテム（ステージ1・2）
- [devlog.md](https://github.com/kwaka1208/quests-template/blob/main/quest-21/devlog.md)：Haruto の devlog（ステージ3）
- [receipt.py](https://github.com/kwaka1208/quests-template/blob/main/quest-21/receipt.py)：直す古いスクリプト（ステージ3）

外のサイト：なし
