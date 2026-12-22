# 第2回 初日 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-02.md`、見本の答えは `answers/chapter-02/` にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第1回の内容。答えは `teacher-01.md`） |
| 20分 | 物語と説明（変数、`+`、f文字列、NameError） |
| 50分 | 実習：ステージ1〜3 |
| 10分 | 振り返り |

## チェックのしくみ

ステージ1〜3のチェックは、学生のファイルの代入の行（`today = "ramen"` など）を別の値に書き換えて、もう一度動かします。`print("Today: ramen")` のように文字を直接書くと、画面の表示が合っていても不合格になります。不合格のときは、どの変数を何に変えたかが表示されます。

変数の名前を変えたり、代入の行を消したりすると「変数 ○○ が見つかりません」と出ます。

## つまずきやすいところ

- `print("today")` と書いて `today` と表示される。`"` で囲むと文字、囲まないと変数、の違いを黒板で並べて見せる
- f文字列の `f` を忘れて `Price: {price} dollars` とそのまま表示される
- `"Price: " + price` で `TypeError` が出る。第6回で扱うので、ここでは「数は f文字列で」とだけ伝える
- ステージ3で、`" INTERN"` の先頭のスペースを忘れても合格しない。`INTERN` の行は直接書いてよい（変数にしなくてよい）

## 第3回の冒頭で使う小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
today = "soup"
print("Today: " + today)
print("today")
```

**問2** 次のコードの空欄に何を書けば、`Price: 4 dollars` と表示されますか。

```python
price = 4
print(___"Price: {price} dollars")
```

**問3** 次のコードを実行すると `NameError: name 'salad' is not defined` になります。何を直せばよいですか。

```python
today = salad
print(today)
```

**答え**

1. `Today: soup` と `today` の2行
2. `f`（f文字列にする）
3. `salad` を `"` で囲む（`today = "salad"`）

## 合言葉

ステージ1は `plate`、ステージ2は `chalk`、ステージ3は `lanyard`。
