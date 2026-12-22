---
title: "Quest 16: Sprint Review II"
pagefind: false
sidebar: {"label": "16 Sprint Review II"}
---

- 回：第9回（中間のまとめ）
- 種類：書くクエスト・2ステージ（教室では時間を区切る）
- 原本：[quests/quest-16/](https://github.com/kwaka1208/quests-template/tree/main/quest-16)

ベータ版のトラブルは片づいた。でも、サーバーは人に怒鳴るし、help は空っぽ。そのうえ Kaito がもう1つバグを見つけた。長い夜になりそうだ。

## このクエストで経験できること

- 第1〜8回で書いたもの（優しいエラーメッセージ、help、バグ報告、コミットメッセージ）を、もう一度自分の力で書く
- 動くファイルと動かないファイルを見比べて、バグの条件を自分で突き止めてから報告する
- 修正のコミットメッセージの1行目を、第1回で練習した型（`type: subject`）で書く

## 進め方

1. ステージ1：`server.py` で次の2つをする。`python check.py --stage 1` → `python quest.py --stage 1`
   - `ERRORS` の2つのメッセージを、落ち着いた短い2文（何が起きたか／次に何をすればよいか）に直し、プレースホルダー `{env}` か `{port}` を使う（Quest 2）
   - 2つの help の文を書く。小文字で始め、ピリオドをつけず、`%(default)s` を使う（Quest 4）
2. ステージ2：`python night.py orders.json` と `python night.py late.json` を試し、2つのファイルを見比べる。`bug-report.md` にバグ報告（Quest 8）、`commit.txt` に修正のコミットメッセージの1行目（`type: subject`）を書く。`python check.py --stage 2` → `python quest.py --stage 2`
3. フラグを現場の Issue（**Submit a Flag**）で提出する

`night.py` は編集しません（バグは報告するだけ）。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-16/README.md)：各ステージで書くもの（どのクエストで学んだかの対応つき）
- [server.py](https://github.com/kwaka1208/quests-template/blob/main/quest-16/server.py)：エラーメッセージと help を書く（ステージ1）
- [night.py](https://github.com/kwaka1208/quests-template/blob/main/quest-16/night.py)、[orders.json](https://github.com/kwaka1208/quests-template/blob/main/quest-16/orders.json)、[late.json](https://github.com/kwaka1208/quests-template/blob/main/quest-16/late.json)：バグのある集計と、予約注文のファイル（ステージ2）
- [bug-report.md](https://github.com/kwaka1208/quests-template/blob/main/quest-16/bug-report.md)・[commit.txt](https://github.com/kwaka1208/quests-template/blob/main/quest-16/commit.txt)：書くバグ報告とコミットメッセージ（ステージ2）

外のサイト：なし
