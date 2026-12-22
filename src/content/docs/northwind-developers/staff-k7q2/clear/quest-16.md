---
title: "Quest 16: Sprint Review II 攻略記録"
pagefind: false
sidebar: {"label": "16 Sprint Review II"}
---

中間ボス（書き）。第2〜8回の書きのルールの組み合わせ。教室で時間を区切る。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | kindle | `server.py` の ERRORS 2つ（叫ばない・冷たい語なし・2文・次の行動の動詞・`{env}` か `{port}`）と help 2つ（小文字・ピリオドなし・60字以内・`%(default)s`）。例：`Port {port} is already in use. Try another port, like --port 8001.` |
| 2 | patch | `python night.py late.json` の `KeyError: 'count'` でバグ報告（番号付き手順、Actual に実際の最後の行、Environment に Python 版）。`commit.txt` は `fix: stop the crash when an order has no count` のように `fix:` |
