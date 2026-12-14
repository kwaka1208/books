---
title: "位置を追いかける"
description: "歩いて移動する利用者の位置を、watchPositionで追いかけ続けます。getCurrentPositionとの違い、追跡を止めるclearWatch、位置が届く間隔と電池の持ち、オプションの決め方を学びます。"
sidebar:
  order: 6
---

:::caution[執筆中]
この章は執筆中です。
:::

スタンプラリーでは、利用者が歩くにつれて位置が変わります。1回調べるだけでなく、位置を追いかけ続けるように書き換えます。

## getCurrentPosition と watchPosition の違い

- 1回だけか、変わるたびに届くか
- watchPosition は番号（watchId）を返す

## startWatching を watchPosition で書き換える

- 前の章のコードとの違い
- デモではなく、開発者ツールで位置を動かして確かめる

## 追跡を止める

- stopWatching と clearWatch
- ページを離れるときに止める（app.js の pagehide）

## 位置が届く間隔とオプション

- 間隔はブラウザと端末が決める
- maximumAge・timeout を追跡用に調整する
- 電池の持ちとのバランス
- 画面を消すと追跡が止まる（ブラウザでできることの限界）

## この章のまとめ

<!-- 要点を3〜4項目で -->
