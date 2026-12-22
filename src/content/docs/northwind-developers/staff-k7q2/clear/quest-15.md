---
title: "Quest 15: Sprint Review I 攻略記録"
pagefind: false
sidebar: {"label": "15 Sprint Review I"}
---

中間ボス（読み）。第2〜8回のジャンルを2つずつ組み合わせる。教室で時間を区切る（エンジンにタイマーはない）。

| ステージ | 答え | 要点 |
| --- | --- | --- |
| 1 | sprout | help ＋ エラー。`python beta.py` は `--env` 必須 → `--help` で `{staging,beta}` → `--env beta` で JSON エラー（line 8）→ 7行目の `]` の後にカンマ。staging で起動すると「Tonight we need the beta server」 |
| 2 | harvest | ドキュメント ＋ Q&A。`get_menu` は 3.0 で削除（Python の「Did you mean: 'fetch_menu'?」も出る）。`fetch_menu()` はリストを返すので `.items()` を外す。フォーラムの採用回答は 2.x 向け（コメントで指摘）、得点の高い回答が 3.0 向け。メニューの 0 セントの品目が答え |
| 3 | orchard | Issue ＋ PR ＋ コメント。open な bug の #63 → 「PR #61 から」→ diff の `TAX = 0.01`（コメントは 10% (0.1)）。refactor と言いながら値を変えていた。`TAX = 0.1` で 770 セント |
