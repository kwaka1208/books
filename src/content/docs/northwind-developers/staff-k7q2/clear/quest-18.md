---
title: "Quest 18: The Reviewer 攻略記録"
pagefind: false
sidebar: {"label": "18 The Reviewer"}
---

コードレビューを書くクエスト。身につける力：**行番号とラベル付きの、ていねいで具体的なコメントを書き、本当のバグだけを blocking にする力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | courtesy | `Decision:` の行と、`- line N: label: ...` を3つ以上（各5語以上、`!!` や rude な語なし）。`question:` で `?` 終わりを1つ |
| 2 | spotlight | 本当のバグは8行目 `if STOCK[item] > n:`（10個あるのに10個取れない。`>=` にすべき）。blocking は8行目だけ（名前などを blocking にすると指摘される）。should・could・please などで直し方を書く。結論は `Request changes` |
| 3 | mentor | 班の人が quest-14 で現場に出したチームのページの PR に、GitHub でレビュー（Submit review まで）。ラベル付きのコメント2つ以上。`python check.py --stage 3 NUMBER`。チェッカーは `git remote` で fork を、API で fork 元を調べ、その PR の reviews と comments を読む（自分の PR は不可）。レビューのあと教員がマージする。**api.github.com の読み取りは未確認** |
