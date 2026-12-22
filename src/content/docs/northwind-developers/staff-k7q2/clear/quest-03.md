---
title: "Quest 3: The Strict Server 攻略記録"
pagefind: false
sidebar: {"label": "03 The Strict Server"}
---

2026-11-11 に IT 企業のモチーフ・3ステージで作り直した版の記録です。身につける力：**`--help` を読む力**。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | quiet | `python nwctl.py --help` の `--log` の `(default: quiet)` |
| 2 | launch | `python nwctl.py deploy --help` にだけある `--approved-by`。`python nwctl.py deploy --approved-by Misaki staging` |
| 3 | checkpoint | `python history.py --setup` → `git log --author=Daiki --grep=backup`。`git log -h` の短い一覧には `--grep`・`--author` が出ない（`git log --help` か Web を読む） |

stage 2 の相手は初日に会った Misaki（quest-00 の答え）。README では名前を直接書かず、ヒントで「初日に迎えてくれた人」と言う。
