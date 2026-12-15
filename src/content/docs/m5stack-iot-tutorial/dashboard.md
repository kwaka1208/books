---
title: "ブラウザで見る"
description: "ブラウザからMQTTに接続し、M5Stackが送った測定値をダッシュボードに表示します。WebSocketでのMQTT接続、グラフ表示、GitHub Pagesでの公開、グループ全員の値を並べる表示を説明します。"
sidebar:
  order: 12
---

:::caution[執筆中]
この章は執筆中です。
:::

M5Stackが送った値を、ブラウザで見られるようにします。

## ブラウザからMQTTにつなぐ

- WebSocketでつなぐ（公開ブローカーは `wss://broker.hivemq.com:8884/mqtt`）
- テンプレートのダッシュボードの構成（`app.js` が土台、`iot.js` を書く）
- 届いた文字は textContent で表示する（公開ブローカーには誰でも送れるため）

## 自分の機器の値を表示する

- `topicsToSubscribe`: 受け取るトピックを決める
- `parseMessage`: トピックを区切り、JSON を読み解く

## グループ全員の値を並べる

- ワイルドカード（`+`）で複数の機器を subscribe する

## GitHub Pagesで公開する

- Settings → Pages で main の / (root) を公開し、`/dashboard/` を開く
- スマートフォンからも見られるようにする

## この章のまとめ

<!-- 要点を3〜4項目で -->
