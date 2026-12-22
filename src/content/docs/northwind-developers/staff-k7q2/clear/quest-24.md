---
title: "Quest 24: The Spec Writer 攻略記録"
pagefind: false
sidebar: {"label": "24 The Spec Writer"}
---

仕様書を書くクエスト（最後のクエスト）。身につける力：**決めごとを番号付きのルールにし、RFC 2119 のキーワードを1ルール1つで使い分ける力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | charter | タイトル、`## Keywords` に RFC 2119、`## Rules` に番号付き5つ以上（1, 2, 3 … と連番）。各ルールにキーワードを大文字で1つだけ（小文字の must・should・may は指摘される）。2つ要るなら分ける |
| 2 | cornerstone | 例の全項目（version・card・points・history・date・change・note）にルール。名前は MUST NOT、note は MAY、最後の100件は SHOULD（MUST にすると指摘される）。`## Example` に正しい JSON（version・card・points・history を含む） |

模範例：

```markdown
1. The file MUST be JSON.
2. `version` MUST be the number `1`.
3. `card` MUST be the letter `C` and four digits, like `C0042`.
4. `points` MUST be a whole number, 0 or more.
5. `history` MUST be a list of changes. The oldest change comes first.
6. Each change MUST have a `date` (YYYY-MM-DD) and a `change` (a whole number).
7. A change MAY have a `note`.
8. The file MUST NOT contain the customer's name.
9. `history` SHOULD keep only the last 100 changes.
```
