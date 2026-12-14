---
title: "サンプルの中身を知る"
description: "サンプルのファイル構成と、画面・地図・保存を受け持つapp.jsと、位置情報を受け持つgeo.jsの役割分担を説明します。位置が届いてからスタンプが押されるまでのデータの流れもつかみます。"
sidebar:
  order: 4
---

:::caution[執筆中]
この章は執筆中です。
:::

書き始める前に、サンプルがどんな部品でできているかを見ておきましょう。すべてを理解する必要はありません。自分が書く場所と、それがどこで使われるかがわかれば十分です。

## ファイルの構成

- index.html・style.css・app.js・geo.js・checkpoints.json・finish/ の役割
- 書くのは geo.js だけ、ほかは用意済み

## checkpoints.json を読む

- タイトル・説明・判定の半径・チェックポイントの配列
- 緯度・経度の書き方

## app.js と geo.js の分担

- app.js: 画面・地図（Leaflet）・スタンプの保存（localStorage）・デモモード
- geo.js: 位置の取得と追跡・エラー・精度・距離・到着の判定
- app.js が geo.js の関数を呼ぶ場所を「geo.js」で検索して確かめる

## データの流れ

- ボタン → checkGeolocationSupport → startWatching → handlePosition → isAccurateEnough / findArrivedCheckpoints → stamp
- 流れを図で示す

## geo.js の空欄を確かめる

- 「ここを書く」とある7つの関数と、それを書く章の対応表

## この章のまとめ

<!-- 要点を3〜4項目で -->
