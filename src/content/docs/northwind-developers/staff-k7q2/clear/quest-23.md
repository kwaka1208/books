---
title: "Quest 23: The Spec Room 攻略記録"
pagefind: false
sidebar: {"label": "23 The Spec Room"}
---

仕様書を読むクエスト。身につける力：**MUST・MUST NOT・SHOULD・MAY の強さを読み分け、実装とデータを仕様に照らす力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | kaito 9 | Kaito の案は価格を書いている（ルール9の MUST NOT）。Daiki の案は `END` がない（ルール7の SHOULD だけ。違反ではない）＝罠。Haruka の案はコメント（MAY）を使い、仕様どおり |
| 2 | N0107 | COUNT 0 はルール4（1〜20）違反。N0106 の 20 は境界で OK。N0105 の SALAD は SHOULD だけ（罠）。`# N0104 was cancelled` はコメント |
| 3 | keystone | `my-orders.nox` を3注文以上で作り `python validate.py my-orders.nox`。SHOULD 違反は warning で合格、MUST 違反は ERROR で不合格（強さの違いを体験） |

`validate.py` は `my-orders.nox` 以外を検証しない（Stage 2 の答えがそのまま出ないように）。
