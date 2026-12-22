---
title: "Quest 22: The Devlog"
pagefind: false
sidebar: {"label": "22 The Devlog"}
---

- 回：第12回（技術ブログ）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-22/](https://github.com/kwaka1208/quests-template/tree/main/quest-22)

廊下で Haruto に呼び止められる。「ポイントの修正の話、devlog に書いてくれない？ 報告書じゃなくて、物語として。何が問題で、何を試して、何を選んだのか。そして、なぜそうしたのか」。

## このクエストで経験できること

- 技術記事（devlog）を英語で書く
- タイトル、冒頭の TL;DR（40語以内）、2つ以上の見出し、100〜300語の本文という形にまとめる
- 判断の理由を `because` で説明し、選ばなかった案と比べる（`but`・`however`・`trade-off`）
- メモ書きを、ちゃんとした文にする。関係する Pull Request（`#58`）にリンクする

前のクエスト（Quest 21）で読んだ devlog を、今度は書く側に回ります。

## 進め方

1. `notes.md`（ポイントの修正についての自分のメモ）を読む
2. ステージ1：`devlog.md` に、タイトル・TL;DR・見出し・本文（100〜300語）を書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：判断の理由と選ばなかった案を書き足し、`#58` にリンクする。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

第12回は書く時間を長く取ります。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-22/README.md)：「devlog の書き方」
- [notes.md](https://github.com/kwaka1208/quests-template/blob/main/quest-22/notes.md)：自分のメモ
- [devlog.md](https://github.com/kwaka1208/quests-template/blob/main/quest-22/devlog.md)：書く devlog

外のサイト：なし（Quest 21 の `devlog.md` が、書き方の見本になる）
