---
title: "Quest 1: The Broken Build 攻略記録"
pagefind: false
sidebar: {"label": "01 The Broken Build"}
---

2026-11-11 に IT 企業のモチーフ・3ステージで作り直した版の記録です。身につける力：**エラーメッセージ（Traceback、JSON の構文エラー、git のマージ衝突）を読む力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | version | `KeyError: 'version'` の最終行。`settings.json` に `"version"` を足して直す |
| 2 | 8 | JSON のエラーが指す行（9）ではなく、本当の間違い（8行目の `]` の後のカンマ抜け）を答える |
| 3 | teamwork | `python checklist.py --setup` → `git status` を読んで衝突を解消（両方の step を残す）→ `python checklist.py` |

Traceback の書式は Python の版で変わる（3.11以降は `^^^`）。パスや Traceback の行番号は問いにしていない。
