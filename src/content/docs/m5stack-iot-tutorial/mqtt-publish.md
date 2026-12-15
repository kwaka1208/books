---
title: "MQTTでデータを送る"
description: "IoTでよく使われる通信方式MQTTで、測定値をインターネットに送ります。ブローカーを介したpublish/subscribeのしくみ、トピックの設計、QoSとretainを説明します。"
sidebar:
  order: 11
---

:::caution[執筆中]
この章は執筆中です。
:::

測った値を、インターネットの向こうに送ります。

## MQTTのしくみ

- ブローカー・publish・subscribe
- HTTPとの違い（つなぎっぱなしで、軽い）

## トピックを設計する

- `m5iot/<グループ名>/<機器ID>/env`
- 機器IDはMACアドレスから作るので、全員が同じテンプレートでもぶつからない

## 測定値を送る

- JSONにまとめて publish する関数を書く
- retain で最後の値を残しておく

## 届いているか確かめる

- パソコンのMQTTクライアントで subscribe して見る

## この章のまとめ

<!-- 要点を3〜4項目で -->
