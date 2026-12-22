# 第4回 メニュー表（2） 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-04.md`、見本の答えは `answers/chapter-04/` にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第3回の内容。答えは `teacher-03.md`） |
| 20分 | 物語と説明（辞書、キーで取り出す、加える・書き換える、KeyError） |
| 50分 | 実習：ステージ1〜3 |
| 10分 | 振り返り |

## ねらい

- 値段は**ドルの小さな整数**にしている。第6回のポイント計算（`round(price * 0.5)`）の伏線のため（`HANDOFF.md` の「ポイントの伏線」）。メニューと値段（curry 7、ramen 8、salad 4、soup 3、sandwich 6）は第5回以降も同じものを使う
- for はまだ使わない。ステージ2は5品を1行ずつ書く。振り返りの問2で、第7回につなげる

## チェックのしくみ

- ステージ1・2は、`prices` の値段を別の値に変えて動かす。値段を直接書くと不合格になる
- ステージ2の `new_item`・`new_price` も変えて動かす
- f文字列の `{ }` の中で `prices["curry"]` と書くと、Python 3.11 以前では、外側と同じ `"` を中で使えずに SyntaxError になる。本文と見本は、いったん変数に入れるか、キーを変数にする（`prices[item]`）書き方にそろえている

## つまずきやすいところ

- `prices[curry]` と `"` を忘れて NameError になる。キーも文字列であることを確かめる
- ステージ2で `prices[menu[0]]` と一度に書く学生がいる。正しいので、そのままでよい
- ステージ3で `prices["Soup"] = 4` と書くと、新しいキーができて組が6つになる。チェックは「3 -> 3」の行で止まる。KeyError にならないことが逆にわかりにくいので、`print(prices)` で中を見せる

## 第5回の冒頭で使う小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
prices = {"tea": 2, "coffee": 3}
print(prices["coffee"])
```

**問2** 次のコードを実行したあと、`prices` の中身はどうなっていますか。

```python
prices = {"tea": 2, "coffee": 3}
prices["tea"] = 4
prices["juice"] = 3
```

**問3** 次のコードは `KeyError: 'Tea'` になります。何を直せばよいですか。

```python
prices = {"tea": 2, "coffee": 3}
print(prices["Tea"])
```

**答え**

1. `3`
2. `{'tea': 4, 'coffee': 3, 'juice': 3}`（tea は書き換わり、juice が加わる）
3. `"Tea"` を `"tea"` にする。キーは大文字と小文字を区別する

## 合言葉

ステージ1は `salt`、ステージ2は `pepper`、ステージ3は `mug`。
