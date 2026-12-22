---
title: "Quest 20: The Release Notes 攻略記録"
pagefind: false
sidebar: {"label": "20 The Release Notes"}
---

CHANGELOG を書くクエスト。物語の山場（v2.0 のリリースで、貢献者の欄に自分の ID が載る）。身につける力：**コミットを使う人向けの変更に選び分け、Keep a Changelog の見出しと BREAKING を書く力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | milestone | 日付を YYYY-MM-DD に。Added：予約注文、points_per_dollar。Fixed：半分の切り上げ、在庫の最後の品、返金ポイント。docs（README）・refactor（tax）・test は書かない（書くと指摘される） |
| 2 | credits | Changed：pickup → pickup_time に **BREAKING**。Removed：quiet に **BREAKING**。Deprecated：points_rate（代わりに points_per_dollar）。`## Contributors` に4人（@haruto-cto・@kaito-m・@daiki-ops・@haruka-m。test や docs だけの人も含む）と自分の ID（`@YOU` のままは不可）。`--stage 2 YOUR-ID` で確認 |

OSS 要素（第11回）：現場のリリースで、実際に学習者を貢献者として載せる活動と重ねる。
