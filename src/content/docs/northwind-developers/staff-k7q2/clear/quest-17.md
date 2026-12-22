---
title: "Quest 17: The Review Room 攻略記録"
pagefind: false
sidebar: {"label": "17 The Review Room"}
---

コードレビューを読むクエスト。身につける力：**レビューの種類（Approve・Comment・Request changes）と、指摘の重さ（blocking・nit・optional・question）を読み分ける力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | balance | `triage.txt` に仕分けを書き `python triage.py`。approved_by: kaito（kaito-m・@kaito-m も可。Daiki の「LGTM!」は Commented なので承認ではない）、must_fix_lines: 15（blocking）、reply_only_lines: 18（question）、free_to_skip_lines: 10, 19, 23（optional と nit 2つ）。どの行が違うかは教えない（総当たりを防ぐ） |
| 2 | gavel | `refund_points()` を `return -points(price)` に。points() や describe(5) の結果を変えるとテストが落ちる |
| 3 | polish | Kaito の nit：1ポイントのときは「1 point」。`python test_review.py --nit`（describe(1) が `A 1-dollar lunch gives 1 point.`、describe(7) は `4 points` のまま） |

nit は「やらなくてもよいが、やってもよい」。Stage 2 で必須だけを直し、Stage 3 で任意の指摘に対応する流れ。
