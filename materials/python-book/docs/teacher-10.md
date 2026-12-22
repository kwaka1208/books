# 第10回 最初のレビュー（2） 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-10.md`、見本の答えは `answers/chapter-10/` にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第9回の内容。答えは `teacher-09.md`） |
| 25分 | 物語と説明（引数、戻り値、print と return、関数の中の変数） |
| 45分 | 実習：ステージ1〜3 |
| 10分 | 振り返り |

## ねらい

- ステージ1の関数 `points(price)` は、Rookie Quest で主人公が「インターンのときに書いたコード」として再会するもの（quest-11）。ポイントの丸めのずれ（`teacher-06.md`）は、この関数に入ったまま Rookie Quest に持ち越す
- チェックで呼ぶ値段は 7、8、3、6、10。ずれが出る値段（1、5、9、13）は呼ばない
- 「表示する関数」と「計算して返す関数」を分ける考え方は、第12回の assert（戻り値を確かめる）につながる

## チェックのしくみ

- 関数だけを読み込んで、決めた引数で呼び、戻り値を比べる。戻り値が `None` のときは「print ではなく return で」と出す
- ステージ2は、`total_points` の中で `points` を呼んでいるかを調べる
- ステージ3は、`show_receipt` の中で `total` と `total_points` を呼んでいるかを調べ、別の名前と注文で1回呼んで表示を比べる

## つまずきやすいところ

- `return` を `for` の中に書いて、1品目だけの合計になる。チェックは `total(["curry", "soup"])` の戻り値の違いを指す
- 関数の中で `print` して、`return` しない。チェックの「None」のメッセージを読ませ、本文の `show_points` の例に戻す
- `total` の中で `total = 0` と、関数と同じ名前の変数を使う。動くこともあるが、読みにくいので `result` などにさせる
- 学生が `points(5)` を試して 2 になったと気づいたら、`teacher-06.md` の「学生が気づいたとき」と同じ対応をする

## 第11回の冒頭で使う小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
def double(n):
    return n * 2


print(double(3) + 1)
```

**問2** 次のコードを実行すると、何が表示されますか。

```python
def double(n):
    print(n * 2)


result = double(3)
print(result)
```

**問3** 次の関数は、`total([3, 4])` で `7` を返すはずが、`3` を返します。なぜですか。

```python
def total(prices):
    result = 0
    for price in prices:
        result = result + price
        return result
```

**答え**

1. `7`
2. `6` と `None` の2行（`double` は表示するだけで、何も返さない）
3. `return` が `for` の中にあり、1回目で関数が終わるから。`return result` のインデントを1段浅くする

## 合言葉

ステージ1は `whisk`、ステージ2は `scale`、ステージ3は `spice`。
