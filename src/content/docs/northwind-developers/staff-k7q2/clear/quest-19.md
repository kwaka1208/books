---
title: "Quest 19: The Release Desk 攻略記録"
pagefind: false
sidebar: {"label": "19 The Release Desk"}
---

CHANGELOG と移行ガイドを読むクエスト。題材は厨房の表示ツール kitchen-display 3.0（Northwind Lunch 本体の CHANGELOG は quest-20 で学習者が書くので、ここでは別の製品にしている）。身につける力：**Added・Changed・Deprecated・Removed と semver を読み、古い起動方法と設定を新しい版に合わせる力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | signal | `--fullscreen` は 2.5.0 で Deprecated、3.0.0 で Removed。CHANGELOG の「Use `--mode full` instead」のとおり `python display.py --mode full`（`--mode` なしだと小さい窓で「Not yet」） |
| 2 | bridge | `"beep": true` → `"sound": "on"`（Removed）、`"font"` → `"font_size"`（Changed・BREAKING、値は large のまま）。beep を消すだけだと「同じ動きを保って」と言われる |
| 3 | glider | `refresh` は Deprecated（警告が出るが動く）。MIGRATION.md：単位が秒 → ミリ秒に変わったので ×1000。`"refresh_ms": 30000`（30 のままだと「0.03秒ごと」と言われる） |

完成形：`python display.py --mode full` と `{"font_size": "large", "sound": "on", "refresh_ms": 30000, "screen": "main"}`

3ステージとも、読んで直して実行すると単語が出る（選択式ではない）。
