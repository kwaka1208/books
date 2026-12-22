---
title: "Quest 11: The Code Notes 攻略記録"
pagefind: false
sidebar: {"label": "11 The Code Notes"}
---

コードの中の英語（docstring とコメント）を読むクエストです。身につける力：**docstring から呼び方を読み取り、`deprecated`・`TODO`・`FIXME` を理解し、古いコメントよりコードを確かめる力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | receipt | `points_for()` の Args は「in dollars, not in cents」。`price = 500` を `price = 5` に直す（500 のままだと 250 ポイント）。結果は 2 ポイント。これが第6回の「ポイントの謎」で、コードに `FIXME: ... See issue #52` がある（直すのは第8回の quest-14） |
| 2 | ticket | `old_bonus()` の docstring に「use weekly_bonus() instead」。`weekly_bonus(5, "fri")`。罠は `bonus_v2()`（`TODO: Do not use this yet`、`FIXME: 10 times`。使うと50ポイント）。`"Friday"` と書くとボーナスが付かない（Args に「three small letters」） |
| 3 | voucher | コメント2か所は「3」だが、コードの `MAX_ITEMS = 5`。5品の注文を作る（6品は ValueError） |

罠は各ステージ1つまで（1：なし、2：作りかけの関数、3：古いコメント）。
