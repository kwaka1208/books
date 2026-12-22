---
title: "Quest 8: The Bug Report 攻略記録"
pagefind: false
sidebar: {"label": "08 The Bug Report"}
---

バグ報告の4要素（題・手順・期待・実際・環境）を書くクエストです。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | label | `issue.md` の TODO をすべて埋める |
| 2 | repro | 手順は番号付き、コマンドは `` ` `` で囲む。Actual に実際のエラー最終行、Environment に Python 版と OS |

記入例（ステージ 2）：題 `Crash when the number of people is 0`、手順 `python tip.py 50 0`、Actual `ZeroDivisionError: float division by zero`（版により `division by zero`）。
