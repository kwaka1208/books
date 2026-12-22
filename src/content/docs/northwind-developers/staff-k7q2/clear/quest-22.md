---
title: "Quest 22: The Devlog 攻略記録"
pagefind: false
sidebar: {"label": "22 The Devlog"}
---

devlog を書くクエスト。身につける力：**TL;DR、見出し、because による理由、選ばなかった案、PR へのリンクを備えた短い記事を書く力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | chapter | タイトル（`# `）、すぐ下に `TL;DR:`（6〜40語）、`## ` の見出し2つ以上、本文100〜300語（コードは数えない）、TODO なし |
| 2 | insightful | `because` を1回以上、`but`・`however`・`trade-off` のどれか、`#58`（または PR の URL）、1文の平均20語以内、英語のみ |

模範例（ステージ 2 合格、約200語）：

```markdown
# Devlog: How I solved the points mystery

TL;DR: A 5-dollar lunch gave only 2 points. I fixed it with a simple rounding rule, and I learned a lot about reviews.

## The problem

Kaito found a strange bug in issue #52. A 3-dollar lunch gave 2 points. A 5-dollar lunch also gave 2 points.
Customers get half of the price as points, so 5 dollars should give 3 points.

I did not know why. So I asked a question on Northwind Answers.
I learned that `round()` rounds 2.5 to 2. It goes to the even number. This is called banker's rounding.

## What I did

I thought about three options. Keeping `round()` was simple, but customers would lose points.
`Decimal` was correct. However, it felt too heavy for one line of code.
I chose `math.floor(price * 0.5 + 0.5)` because it is short and correct for our prices.

I sent the fix in PR #58. Misaki found a real bug in my review: refund points went the wrong way.
I fixed it, and the PR was merged.

## What's next

My name is in the contributors of v2.0.0. That made me very happy.
Next, Haruto will move the points to cents. I want to review that pull request.
```
