---
title: "Quest 5: The Docs Room"
pagefind: false
sidebar: {"label": "05 The Docs Room"}
---

- 回：第4回（ドキュメント）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-05/](https://github.com/kwaka1208/quests-template/tree/main/quest-05)

ドキュメント担当の Haruka の部屋には、何でもある。「ただし、正しいページにたどり着ければ、の話」。

## このクエストで経験できること

- Python の公式ドキュメント（英語）で、目的の関数のページを探し、項目（"Added in version ..." など）を読む
- ライブラリのドキュメントには版ごとのページがあり、自分が使っている版に合ったページを読む必要があることを知る
- 古い版向けに書かれたスクリプトを、今の版のドキュメントを読んで直す

## 進め方

1. ステージ1：Python 3.12 のドキュメントで、`math` モジュールから整数の平方根を返す関数を探し、それが追加された版を答える
2. ステージ2：`python find_person.py` を実行すると動かない（`phonebook` の古い版向けに書かれている）。`docs/index.md`（または Web サイト）から今の版のドキュメントを読み、`find_person.py` を直して実行する。Yui のメモを答える
3. ステージ3：`find_person.py` を変えて、とても古い電話帳 `old.book` から Misaki を探す。Misaki のメモを答える
4. フラグを現場の Issue（**Submit a Flag**）で提出する

`find_person.py` は編集してよく、`phonebook` ライブラリと電話帳は編集しません。

## 参照するサイトとドキュメント

外のサイト

- Python の公式ドキュメント：https://docs.python.org/ （このクエストでは英語のまま読む）
  - Python 3.12：https://docs.python.org/3.12/ （ステージ1）
  - The Python Standard Library：https://docs.python.org/3.12/library/index.html
  - Built-in Types：https://docs.python.org/3.12/library/stdtypes.html
- Northwind Developers の `phonebook` のドキュメント：https://books.crssrds.jp/northwind-developers/docs/phonebook/ （ステージ2・3。中身は `docs/` と同じ）

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-05/README.md)：「項目の読み方」「ライブラリのドキュメント」
- [docs/index.md](https://github.com/kwaka1208/quests-template/blob/main/quest-05/docs/index.md)：`phonebook` のドキュメントの入口（[v1](https://github.com/kwaka1208/quests-template/blob/main/quest-05/docs/v1/quickstart.md)・[v2](https://github.com/kwaka1208/quests-template/blob/main/quest-05/docs/v2/quickstart.md) の quickstart・api・faq）
- [find_person.py](https://github.com/kwaka1208/quests-template/blob/main/quest-05/find_person.py)：直すスクリプト
- `staff.book`・`old.book`：電話帳
