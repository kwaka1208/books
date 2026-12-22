---
title: "Quest 10: The Good Question 攻略記録"
pagefind: false
sidebar: {"label": "10 The Good Question"}
---

Q&A サイトに出す質問を書くクエストです。身につける力：**具体的なタイトル、単独で動く最小のコード、実際の出力、試したことをそろえて質問する力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | query | `question.md` の題と4つの見出し（What I want to do / Code / What happened / What I tried）の TODO を埋める |
| 2 | focus | 題は `?` で終わる5〜20語の疑問文（help・urgent は不可）。Code は `python` のコードブロックで10行以内。チェッカーが空のフォルダで単独実行するので、`points.py` を import すると不合格。What happened に出力を1行そのまま写す。What I tried は箇条書き |

記入例（ステージ 2）：題 `Why does round(2.5) give 2 and not 3 in Python?`、コード `print(round(5 * 0.5))`、What happened にコードブロックで `2`。

題材の答え：Python の `round()` は、ちょうど半分のとき偶数に丸める（banker's rounding）。`round(2.5)` は 2、`round(3.5)` は 4。授業の振り返りで、質問への「答え」として紹介できる（https://docs.python.org/3/library/functions.html#round の Note）。
