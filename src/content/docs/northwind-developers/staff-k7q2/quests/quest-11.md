---
title: "Quest 11: The Code Notes"
pagefind: false
sidebar: {"label": "11 The Code Notes"}
---

- 回：第7回（コードコメント）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-11/](https://github.com/kwaka1208/quests-template/tree/main/quest-11)

Northwind Lunch v2.0 のリリースに向けて、ランチのポイントの古いコードを任される。Misaki は「メモは人のために書く。ただし、メモがいつも最新とは限らない」と言う。

## このクエストで経験できること

- コードの中の英語（docstring とコメント）を読む
- docstring の Args・Returns から、関数の正しい呼び方（引数の単位など）を読み取る
- `deprecated`・`TODO`・`FIXME` の意味を知り、使えなくなった関数の代わりを見つける
- コメントとコードが食い違うときは、コードを確かめる

## 進め方

1. `lunch_points.py` を読む（編集しない）
2. ステージ1：`points_for()` の docstring を読み、5ドルのランチのポイントをたずねるように `price_check.py` を直して実行する
3. ステージ2：もう使えない `old_bonus()` について docstring とコメントを読み、`bonus_check.py` を直して実行する
4. ステージ3：コードが本当に受け付けるいちばん大きな注文を作るように `order_check.py` を直して実行する
5. どのスクリプトも、うまく動くと単語を表示する。その単語でステージに答え、フラグを現場の Issue（**Submit a Flag**）で提出する

チェック用スクリプトで編集してよいのは、`Edit this line` の下の行だけです。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-11/README.md)：「docstring の読み方」「コメントのメモ」「コメントとコードが食い違うとき」
- [lunch_points.py](https://github.com/kwaka1208/quests-template/blob/main/quest-11/lunch_points.py)：読むコード（docstring とコメント）
- [price_check.py](https://github.com/kwaka1208/quests-template/blob/main/quest-11/price_check.py)・[bonus_check.py](https://github.com/kwaka1208/quests-template/blob/main/quest-11/bonus_check.py)・[order_check.py](https://github.com/kwaka1208/quests-template/blob/main/quest-11/order_check.py)：直すスクリプト

外のサイト：なし
