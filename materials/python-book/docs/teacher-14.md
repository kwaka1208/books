# 第14回 引き継ぎの準備 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-14.md`、見本の答えは `answers/chapter-14/`（`lunch.py`・`stage1.py`・`stage2.py`・`README.md`）にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第13回の内容。答えは `teacher-13.md`） |
| 20分 | 物語と説明（モジュール、import と from、README、GitHub） |
| 50分 | 実習：ステージ1〜3と、GitHub に置く |
| 10分 | 振り返り |

## 準備（授業の前に）

- **GitHub のアカウントを学生に作らせてよいか**を、学校の方針で確かめておく。年齢やメールアドレスの扱いに決まりがある学校もある
- 作らせない場合は、「GitHub に置く」は教員の画面で見せるだけにし、学生はステージ3までで終える
- 作らせる場合も、本名・学校名を書かせない。アカウント名もニックネームにさせる

## ねらい

- この本で GitHub が出てくるのは、この回だけ。Python と Git を同時に覚えさせないため、Git のコマンドは使わず、ブラウザーからのアップロードだけにしている
- Rookie Quest では、主人公は入社後に GitHub の PR で仕事をする。この回は、その入り口
- `lunch.py` は、Rookie Quest で主人公が再会する「インターンのときのコード」の形になる

## チェックのしくみ

- ステージ1・2は、`stage1.py`・`stage2.py` に `import lunch` があるか、`def` や値段の辞書を書いていないかを確かめる
- ステージ2は、`lunch.py` の `show_receipt` を別の名前と注文で呼んで、表示を確かめる
- ステージ3は `README.md` を読む。題、「（ここに…）」の書きかえ、3つの見出しとその下が空でないこと、「使い方」に python、「ファイル」に lunch.py があることを確かめる
- GitHub に置けたかは確かめない。机間指導で、リポジトリのページを見せてもらう

## つまずきやすいところ

- ターミナルの人で、`lunch.py` を別のフォルダに置いて ModuleNotFoundError
- Colab で、`%%writefile lunch.py` のセルを直したあと ▶ を押し忘れ、古い `lunch.py` のまま AttributeError になる
- ステージ2で、移した関数の中の `lunch.` を消し忘れて `NameError: name 'lunch' is not defined`（`lunch.py` の中では `lunch` を import していないため）
- README の見出しの `#` のあとのスペースを忘れる（`##使い方`）。チェックは「見出しがありません」と出す

## 第15回の冒頭で使う小テスト

最終回なので、小テストは「ふりかえり」の形にします。答え合わせは、隣の人と説明し合って行います。

**問1** `lunch.py` に `def points(price):` があります。別のファイルから使うには、どう書きますか。2通り書いてください。

**問2** `ModuleNotFoundError: No module named 'lunch'` が出ました。確かめることを2つ挙げてください。

**問3** README に書くとよいことを3つ挙げてください。

**答え**

1. `import lunch` のあと `lunch.points(7)`、または `from lunch import points` のあと `points(7)`
2. ファイルの名前の綴り。同じフォルダに置いてあるか（Colab なら、`%%writefile` のセルを実行したか）
3. 何をするプログラムか、使い方（動かすコマンド）、ファイルの説明、作った人（ニックネーム）など

## 合言葉

ステージ1は `parcel`、ステージ2は `bridge`、ステージ3は `compass`。
