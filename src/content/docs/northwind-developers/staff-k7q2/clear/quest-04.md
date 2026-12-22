---
title: "Quest 4: The Clear Help 攻略記録"
pagefind: false
sidebar: {"label": "04 The Clear Help"}
---

2026-11-11 に IT 企業のモチーフ・3ステージで作り直した版の記録です。身につける力：**help を書く力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | clarity | `report.py` の空の `help=""` 5つを書く（小文字で始める、末尾にピリオドなし、60字以内、名前の繰り返しだけにしない） |
| 2 | horizon | 既定値のある `--days`・`--format` に `%(default)s`、`description` を1文で書く。`--help` が動くことも確かめる |

旧版にあった epilog の例の実行チェックは、3ステージに絞るため外した。
