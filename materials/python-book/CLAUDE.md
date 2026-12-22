# Python ブック（Northwind インターン編）

Python 初学者向けの、実習つきの教材です。経緯・決定事項・次の作業は `HANDOFF.md` にあります。作業を始める前に読んでください。

## ファイルの置き場所

- 学生が読む本文：`books` サイトの `src/content/docs/python-book/`（`chapter-XX.md`）。公開リポジトリなので、学生に見せない内容は書かない
- 教員メモ（授業の流れ、小テストの答え、つまずきと声かけ、合言葉）：このフォルダの `docs/teacher-XX.md`
- 課題・チェック・テスト・配布物の作成：このフォルダ（`materials/python-book/`）
- 見本の答え：`answers/chapter-XX/`（配らない。テストと道具が使う）
- 全部の回のチェックが使う共通部品：`common/checklib.py`

## 守ること

- 学生に見せる説明は日本語。物語はだ・である調の短い文、手順と説明はです・ます調
- 物語では「〜なの」「〜のよ」「〜かしら」を使わない。主人公は「自分」か主語なしで書き、性別を決めない
- 値段は**ドル**。Rookie Quest に合わせる（理由は `HANDOFF.md` の「ポイントの伏線」）
- その回までに教えていない文法を、課題・ヒント・見本に使わない
- 順位・点数・ランキングをつけない
- 本名や学校名を書かせない（ニックネームを使う）
- Python 3.10 以上、標準ライブラリだけで動かす（例外は第13回のグラフの matplotlib）
- ターミナルと Colab の両方で進められるようにする。画面クリアや色付き表示は使わない
- エラーメッセージや実行結果は、実際に動かして確かめてから原稿に載せる
- 絵文字は使わない

## コマンド

    python3 -m unittest discover tests   # チェックのテスト
    python3 build.py                     # 配布物（zip と ipynb）を dist/ に作る
    python3 tools/show.py 05 2 curry 2   # 第5回ステージ2の見本を、入力 curry, 2 で動かして画面を見る
    python3 tools/show.py 05 2 --check   # 見本をチェックに通す
    python tools/run_notebook.py 05 --answers --input Kei   # ノートブックを見本で通す（IPython が要る）

`chapter-XX/`・`common/`・`build.py` を直したら、テストと build.py を実行します。
課題ファイルを試しに動かすときは、`tools/show.py` を使い、`chapter-XX/` の中で直接動かさない（課題ファイルを上書きしやすい）。
