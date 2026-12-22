---
title: "Quest 13: The Review Board 攻略記録"
pagefind: false
sidebar: {"label": "13 The Review Board"}
---

PR の説明文と diff、コミットの履歴を読むクエストです。身につける力：**説明文と diff を照らし合わせ、`-`・`+`・変更なしの行を読み分け、バグを入れたコミットを差分で特定する力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | tests/test_preorder.py | 説明文の Changes には `tests/test_preorder.py` があるが、diff にない（テストを書いたと言って入れ忘れている。レビューで指摘すべき点） |
| 2 | 30 | `settings.py` の `+MAX_PREORDERS = 30`。罠は変更なしの行（先頭が空白）の `MAX_ITEMS = 5`。数を答える問いなので2択にならない。なお README に残る `12:00` は更新漏れ（PICKUP_TIME は 12:30 に変わった）で、レビューで指摘したい点 |
| 3 | birch | `python check_preorder.py` は30件目で失敗。履歴は PR #57 マージ後の main（コミット5つ）。`git log -p` で、`refactor: make the limit check easier to read`（Daiki）が `>= MAX_PREORDERS` を `>= MAX_PREORDERS - 1` に変えて上限を1つ減らしている。`fix: correct a typo` は誤字を直しただけのおとり |
