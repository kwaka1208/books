---
title: "Quest 9: The Help Forum 攻略記録"
pagefind: false
sidebar: {"label": "09 The Help Forum"}
---

Q&A サイトの回答を読み比べるクエストです。身につける力：**採用・得点・日付・コメント・Edit を見て、使ってよい回答を選ぶ力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | beacon | `mapping.py` の先頭の Kaito のメモの URL（`answers/q-1042/`＝`forum/q-1042.md`）。採用された回答（2016、`from collections import Mapping`）は 3.10 以降で ImportError。コメントのとおり最多得票の `collections.abc` を使う。`type(value) == dict` と `hasattr(value, "keys")` はテストで落ちる |
| 2 | meteor | `export.py` の `TypeError: Object of type date is not JSON serializable` でフォーラムを検索 → `q-2210.md`（duplicate で閉鎖。回答の「日付を消す」は不合格）→ `q-0877.md` の `json.dumps(order, default=str)`。`isoformat()` の回答でも合格 |
| 3 | prism | `tickets.py` の先頭の Daiki のメモの URL（`answers/q-1500/`＝`forum/q-1500.md`）。最多得票の `lstrip("ticket-")` は、コメントの指摘どおり `ticket-kettle` で `le` になり不合格。採用された回答（`startswith`）か、Edit の `removeprefix()` で合格 |

罠は各ステージ1つ（1：採用された古い回答、2：duplicate 側の回答、3：得点の高い間違った回答）。
