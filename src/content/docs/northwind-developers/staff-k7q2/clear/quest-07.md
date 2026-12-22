---
title: "Quest 7: The Support Desk 攻略記録"
pagefind: false
sidebar: {"label": "07 The Support Desk"}
---

Issue スレッドの読み方（ラベル・状態・メンテナの発言・`+1`・workaround）を学ぶクエストです。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | 2.3.1 | 修正が入る版。2.3.0（利用者の勘違い）と2.4.0（次の機能追加版）は罠 |
| 2 | paper | `NOTES_ENCODING=utf-8` を設定して `python notes.py save`。`NOTES_UNICODE` は効かない（メンテナが否定） |
| 3 | lamp | `issues/issue-304.md`（open・bug・非 duplicate）の手順 `python notes.py list --pinned` |

罠は1ステージに1つ。302 は closed、303 は duplicate、301 は enhancement、305 は question で除外される。
