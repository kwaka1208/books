---
title: "Quest 5: The Docs Room 攻略記録"
pagefind: false
sidebar: {"label": "05 The Docs Room"}
---

2026-11-11 に IT 企業のモチーフ・3ステージで作り直した版の記録です。身につける力：**公式ドキュメントを読む力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | 3.8 | https://docs.python.org/3.12/library/math.html の `math.isqrt` の最後の `Added in version 3.8.`（2026-11-12 に確認。`/3/` は 3.15 版で、isqrt の項目が `math.integer` に移り、注記もなくなったため、版を固定した） |
| 2 | ember | `find_person.py` を v2 のドキュメントで直す（`open_book`・`find`・`note()`）。まず `phonebook.__version__` を確かめる |
| 3 | canvas | `old.book` の1行目 `PHONEBOOK 1` → FAQ の `format=1`。`open_book("old.book", format=1)` |

旧版の `dict.get` の問いは、3ステージに絞るため外した。
