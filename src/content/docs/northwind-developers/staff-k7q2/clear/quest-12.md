---
title: "Quest 12: The Docstring Desk 攻略記録"
pagefind: false
sidebar: {"label": "12 The Docstring Desk"}
---

docstring を書くクエストです。身につける力：**動詞の原形で始まる要約と、コードに合った Args・Returns・Raises を書く力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | summary | 3つの関数の1行目。大文字で始まる動詞の原形（`Returns` や `This function` は不可）、`.` で終わる、72字以内、2行目は空行 |
| 2 | signature | `total_price`：Args（items・tax_rate）と Returns。`find_item`：Args（name）・Returns・Raises（KeyError）。`print_menu`：引数も戻り値もないので要約だけ（Args や Returns を書くと指摘される） |

チェッカーはコードを実行せず、構文の解析（ast）で引数・return・raise を調べる。
