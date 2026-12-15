---
title: "テンプレートから始める"
description: "この本で使うテンプレートから自分のリポジトリを作り、M5Stackに初めてプログラムを書き込みます。テンプレートの構成、機種の選び方、シリアルモニターでのデバッグ、つまずいたときに使う各章の完成コードを紹介します。"
sidebar:
  order: 5
---

:::caution[執筆中]
この章は執筆中です。
:::

テンプレートから自分のリポジトリを作り、M5Stackにプログラムを書き込んでみます。

## テンプレートから自分のリポジトリを作る

- Use this template で作る
- クローンしてVS Codeで開く

## テンプレートの中身

- `platformio.ini`（機種ごとの設定。環境 `m5stack-cores3` `m5stack-core2` `m5stack-basic`）
- `src/main.cpp`（用意済みの枠組み。「iot.cpp の○○」のコメントが目印）
- `src/iot.cpp`（自分が書くファイル）
- `include/iot.h`（main.cpp と iot.cpp の約束事）
- `include/config.h`（名前・グループ名・場所・間隔など、自由に変える設定）
- `include/secrets.example.h`（接続情報の見本）
- `dashboard/`（ブラウザのダッシュボード。`iot.js` を書く）
- `answers/`（各章の完成コード。`06-display-buttons` 〜 `16-security`）

## 機種を選んで書き込む

- PlatformIOで環境（cores3・core2・basic）を選ぶ
- ビルドと書き込み
- 「まだ書いていません」の画面が出れば成功

## シリアルモニターで中を見る

- `Serial.printf` でパソコンに文字を送る
- マイコンのデバッグはここから

## 遅れたとき・つまずいたとき

- `answers/<章>/iot.cpp` を `src/iot.cpp` に、`answers/<章>/iot.js` を `dashboard/iot.js` にコピーすれば、その章の終わりから始められる

## この章のまとめ

<!-- 要点を3〜4項目で -->
