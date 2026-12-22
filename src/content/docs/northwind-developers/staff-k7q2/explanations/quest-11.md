---
title: "Quest 11: The Code Notes の解説"
pagefind: false
sidebar: {"label": "11 The Code Notes"}
---


## このクエストで身につけたこと


コードの中の英語（docstring とコメント）を読み、正しい使い方を見つけました。


## ステージごとの解説

- ステージ 1（receipt）：points_for() の Args に「in dollars, not in cents」とあります。500 ではなく 5 を渡します。<br>結果は 2 ポイント。Quest 10 の「ポイントの謎」です。コードには FIXME（要修正）のコメントが付いていました。直すのは次の回です。
- ステージ 2（ticket）：old_bonus() の docstring に「use weekly_bonus() instead」とありました。<br>bonus_v2() は TODO（未完成）と FIXME（既知のバグ）が付いた作りかけです。使ってはいけません。<br>曜日は Args のとおり "fri"（小文字3文字）で書きます。
- ステージ 3（voucher）：コメントは「3品まで」でしたが、コードは MAX_ITEMS = 5。コメントは古くなることがあります。<br>食い違ったら、実際に動くコードを信じます。

## 覚えておきたい言葉


Args / Returns / Raises（引数 / 戻り値 / 起きるエラー） / NOTE（注意） / TODO（やり残し）


FIXME（要修正のバグ） / deprecated, use ... instead（非推奨。代わりに〜を使う）


## 実際の開発では


python -m pydoc モジュール名 で、ファイルを開かずに docstring を読めます。覚えておくと便利です。
