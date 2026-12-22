---
title: "Quest 21: The Postmortem Room 攻略記録"
pagefind: false
sidebar: {"label": "21 The Postmortem Room"}
---

ポストモーテムと devlog を読むクエスト。身につける力：**時系列と根本原因を読み分け、action items の担当と状態、記事の TL;DR と選ばなかった理由を読み取る力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | pickup | 根本原因：本番の設定が古い名前 `pickup` のままだった（quest-20 で学習者自身が CHANGELOG に BREAKING と書いた名前変更）。罠は Timeline 09:20 のデータベース（Root cause で「not the cause」と否定） |
| 2 | alert | Owner が TBD の action item は「no orders for 10 minutes で alert を送る」 |
| 3 | ledger | devlog の結論（cents as int）どおりに `receipt.py` の `PRICES = [1.1, 2.2]` を `[110, 220]` に直して実行。float のままは「Not yet」、Decimal は「チームは選ばなかった」、`[11, 22]` などは単位の指摘が出る |

物語：v2.0 リリース翌朝の障害。第15回の発表（ポストモーテム）の予習。
