---
title: "Quest 13: The Review Board"
pagefind: false
sidebar: {"label": "13 The Review Board"}
---

- 回：第8回（Pull Request）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-13/](https://github.com/kwaka1208/quests-template/tree/main/quest-13)

Haruto が v2.0 の目玉機能「予約注文（pre-order）」を作り終え、Pull Request #57 を出した。マージの前に誰かがじっくり読むのがルール。今日はその「誰か」をやる。

## このクエストで経験できること

- Pull Request の説明文と diff を読み比べ、説明文に書いてあることが本当に diff にあるかを確かめる
- diff の `-`（消した行）と `+`（足した行）を読み分け、マージ後のコードの動きを読み取る
- 複数のコミットの中から、バグを入れたコミットを差分で見つける（`git log -p`・`git show` など）

## 進め方

1. `pr-57.md`（説明文）と `pr-57.diff`（変更点）を読む
2. ステージ1：説明文の Changes にあるのに diff にないファイルを見つけて答える
3. ステージ2：diff を読み、マージ後にキッチンが受けられる予約注文の最大数を答える
4. ステージ3：`python history.py --setup` でマージ後の `main` の履歴（コミット5つ）を作り、`python check_preorder.py` を実行するとチェックが失敗する。原因になったコミットを見つけ、そのメッセージの合言葉を答える
5. フラグを現場の Issue（**Submit a Flag**）で提出する

クエストのファイルは編集しません。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-13/README.md)：「プルリクエストの説明文の読み方」「diff の読み方」「バグを入れたコミットを探す」
- [pr-57.md](https://github.com/kwaka1208/quests-template/blob/main/quest-13/pr-57.md)：Pull Request #57 の説明文
- [pr-57.diff](https://github.com/kwaka1208/quests-template/blob/main/quest-13/pr-57.diff)：Pull Request #57 の diff
- [history.py](https://github.com/kwaka1208/quests-template/blob/main/quest-13/history.py)・[check_preorder.py](https://github.com/kwaka1208/quests-template/blob/main/quest-13/check_preorder.py)：履歴を作ってテストする（ステージ3）

外のサイト：なし
