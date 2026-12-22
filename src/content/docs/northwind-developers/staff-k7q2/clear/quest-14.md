---
title: "Quest 14: The Proposal 攻略記録"
pagefind: false
sidebar: {"label": "14 The Proposal"}
---

PR のタイトルと説明文を書くクエストです。身につける力：**`type: subject` のタイトル、Summary・Changes・How to test、`Closes #N` を書き、diff と過不足なく一致させる力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | banner | バグ修正なので `fix:`。小文字・動詞の原形・ピリオドなし・72字以内。例：`fix: round half up when giving points` |
| 2 | blueprint | `Closes #52`（別の番号は不可）。Changes に diff の3ファイル（`points.py`・`tests/test_points.py`・`README.md`）をすべて書き、diff にないファイルを書かない（quest-13 の Stage 1 と対）。How to test は番号付き2手順以上 |
| 3 | debut | 現場に Issue（Team page のフォーム）→ fork でブランチ `team-page` → `team/YOUR-ID.md`（ひな型 `team-page.md` から。英語、TODO なし、`- ` の項目2つ以上）だけをコミット → upstream へ PR。チェッカーは `git remote` で fork を、GitHub API で fork 元を調べ、本人の最新の PR を読む（Codespaces の `GITHUB_TOKEN` があれば使う）。タイトル、3つの見出し、`Closes #N`（本人が立てた Issue）、変更ファイルが `team/ID.md` だけであることを確認。**マージはしない**（第10回の quest-18 で班の人がレビューし、そのあと教員がマージ） |

物語：第6回の「ポイントの謎」（`round(2.5)` が 2）を、新人の初めての PR で直す。

注意：この作業環境からは api.github.com に届かなかったため、ステージ 3 の API の読み取りは偽の応答でのみ確認した。通しリハーサルで実際の Codespaces から確かめること。
