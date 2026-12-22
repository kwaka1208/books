---
title: "第12回 壊しに来る人"
description: "例外処理（try と except）と assert を学びます。思いがけない入力でも止まらないプログラムにし、関数が正しく動くことをテストで確かめます。"
sidebar:
  order: 304
---

## この回で学ぶこと

- `try` と `except` で、エラーが起きたときの動きを決められる
- 正しい入力が来るまで、くり返したずねられる
- `assert` で、関数が正しい値を返すかを確かめるテストを書ける

## 小テスト

**問1** 次のコードを2回続けて実行すると、`note.txt` の中身はどうなりますか。

```python
with open("note.txt", "w", encoding="utf-8") as file:
    file.write("Hello\n")
```

**問2** 次のコードで、`orders` の2件目の品名を取り出すには、何と書きますか。

```python
orders = [["Taro", "curry"], ["Aki", "soup"]]
```

**問3** CSV から読んだ `row["price"]` に `+ 1` をすると、エラーになりました。なぜですか。どう直しますか。

## 物語：Kaito の来訪

「やあ。壊しに来たよ」

にこにこしながら隣に座ったのは Kaito だ。品質を確かめる担当、QA というらしい。

Kaito は、お会計のプログラムを動かした。`Order:` に `curry`。`How many:` に、`two`。

プログラムは、赤い文字を吐いて止まった。

「ほら。お客さんは、こっちが思ってもみないものを打つんだ。`two` とか、`0` とか、何も打たずに Enter とか」

Kaito は楽しそうだ。でも、意地悪で言っているのではないらしい。

「僕の仕事は、お客さんより先に壊すこと。お客さんの前で止まるより、ずっといいでしょ？」

それから、もう1つ、と Kaito は言った。

「前に作ってた関数、今は正しく動いてる。でも誰かが直したとき、うっかり壊したら？ それをすぐ見つけるしかけも、作っておきたいんだ」

**今日の依頼**

> From: Kaito
>
> 件名：壊れにくくしてほしい
>
> どんな入力をされても止まらないお会計にしてください。それから、関数が正しく動いているかを、いつでも確かめられるテストを書いてください。

## 説明：例外処理とテスト

### エラーを受け止める：try と except

プログラムの途中で起きるエラーを**例外**といいます。`try:` の下に「エラーが起きるかもしれない行」を、`except エラーの名前:` の下に「そのエラーが起きたときにする仕事」を書きます。

```python
try:
    count = int(input("How many: "))
    print(f"You ordered {count}.")
except ValueError:
    print("Please type a number.")
```

```
How many: two
Please type a number.
```

`int("two")` で `ValueError` が起きると、`try` の中の残りの行は飛ばされ、`except ValueError:` の下が動きます。エラーが起きなければ、`except` の下は動きません。プログラムは止まらずに、その先へ進みます。

`except` に書くエラーの名前は、エラーの最後の行の最初の言葉（`ValueError`、`KeyError` など）です。

### 正しい入力が来るまでくり返す

`while` と組み合わせると、正しい答えが来るまで、何度でもたずねられます。

```python
count = 0
while count < 1:
    try:
        count = int(input("How many: "))
        if count < 1:
            print("Please type 1 or more.")
    except ValueError:
        print("Please type a number.")
```

`count` が 1 以上になるまで、くり返しが続きます。

品名のように、`if` で確かめられるものは、`try` を使わずに書けます。`not in` は `in` の反対で、「中にない」という条件です。

```python
item = input("Order: ")
while item not in prices:
    print(f"Sorry, no {item} today.")
    item = input("Order: ")
```

### テストを書く：assert

`assert 条件` は、「この条件は成り立っているはず」と書いておく命令です。成り立っていれば何も起きず、成り立っていなければ `AssertionError` で止まります。

```python
def points(price):
    return round(price * 0.5)


assert points(7) == 4
assert points(8) == 3
print("All tests passed.")
```

```
    assert points(8) == 3
           ^^^^^^^^^^^^^^
AssertionError
```

`points(8)` は `4` なので、2つ目の `assert` で止まりました。`line` の数字を見れば、どのテストが通らなかったかがわかります。このように、関数を決めた値で呼んで、戻り値が正しいかを確かめるコードを**テスト**といいます。

テストが全部通れば、最後の `print` まで進みます。関数を直したら、テストを動かします。`All tests passed.` が出れば、壊していないことがわかります。

### よいテストとは

テストは、関数が**壊れたときに止まる**ものでなければ役に立ちません。たとえば `points` を確かめるのに、偶数の値段だけを使うと、`price // 2` と間違えて書かれても見つけられません。8 の半分は、どちらで計算しても 4 だからです。

- 奇数と偶数の両方を試す
- 空のリスト `[]` のような、はしっこの値も試す
- 1つだけでなく、2つ以上の組み合わせも試す

### Misaki のメモ

- `try` の中には、エラーが起きそうな行だけを入れる。何でも入れると、どこで起きたエラーかわからなくなる
- `try:` だけ書いて `except` を書き忘れると、`SyntaxError: expected 'except' or 'finally' block`
- テストが止まったら、まず「テストの正しい値」が本当に正しいかを、紙の上で計算し直す。関数ではなく、テストのほうが間違っていることもある
- テストに使う値段は、メニューにある値段（7、8、4、3、6 ドル）にする

## 実習：ステージ1〜3

### ステージ1：数字じゃない数

`stage1.py` は第6回のお会計です。`How many:` に `two` と打つと止まります。`try` と `except` を使って、数として読めない答えのときは `Please type a number.` と表示して終わるようにしてください。

```
Order: curry
How many: two
Please type a number.
```

数として読める答えのときは、今までどおり合計とポイントを表示します。

チェックは `curry, two`・`soup, 2.5`・`curry, 2` を入力して、3回動かします。

### ステージ2：何を打たれても止まらない

何を打たれても止まらないお会計のプログラムを書いてください。

- 品名がメニューにないときは `Sorry, no ○○ today.` と表示して、もう一度 `Order: ` でたずねる
- 数が数として読めないときは `Please type a number.`、1 より小さいときは `Please type 1 or more.` と表示して、もう一度 `How many: ` でたずねる
- 品名と数がそろったら、合計とポイントを表示する

```
Order: pizza
Sorry, no pizza today.
Order: curry
How many: two
Please type a number.
How many: 0
Please type 1 or more.
How many: 2
Total: 14 dollars
Points: 8
```

チェックは、Kaito が考えた意地悪な入力（大文字の `Curry`、`-1`、何も打たない Enter など）を流し込みます。

### ステージ3（挑戦）：テストで守る

`stage3.py` には、第10回の関数 `points`・`total`・`total_points` が書いてあります。この関数は直さずに、その下に `assert` でテストを書いてください。

- 3つの関数それぞれに、少なくとも1つずつ、全部で4つ以上の `assert` を書く
- テストが全部通ったら、最後に `All tests passed.` と表示する

チェックは、Kaito が関数をわざと壊したものを、いくつか用意しています。壊した関数でテストを動かして、どれもテストが止めるかを確かめます。止められなかった壊れ方があれば、教えてくれます。

## クリアしたら

ステージ2に合格すると、Kaito のひとことが表示されます。

```
Kaito: 何を打っても止まらない。壊しに来た僕の負けだね。
```

**振り返り（紙に書いて出す）**

1. Kaito の意地悪な入力の中で、思いつかなかったものはどれ？
2. テストがあると、どんなときに助かる？
