---
title: "画面とボタン"
description: "M5Unifiedライブラリで画面に文字を表示し、ボタンの操作を受け取ります。setup()とloop()の役割、CoreS3・Core2・Basicで同じボタン操作にするしくみを説明します。"
sidebar:
  order: 6
---

:::caution[執筆中]
この章は執筆中です。
:::

マイコンのプログラムの基本形と、画面・ボタンの扱い方を学びます。

## setup() と loop()

- 電源を入れると setup() が1回、そのあと loop() がずっと繰り返される

## 画面に表示する

- M5.Display の使い方（文字・色・位置）
- 測定値を表示する関数を書く

## ボタンを使う

- BtnA・BtnB・BtnC と wasPressed()
- Core2は画面の下のタッチ部分、CoreS3は画面の下の端がボタンになる（M5Unified の機能。CoreS3 はテンプレートで `M5.setTouchButtonHeight()` を設定済み）
- ボタンで画面を切り替える

## 音を鳴らす

- M5.Speaker.tone()

## この章のまとめ

<!-- 要点を3〜4項目で -->
