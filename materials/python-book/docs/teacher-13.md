# 第13回 売れ筋レポート 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-13.md`、見本の答えは `answers/chapter-13/` にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第12回の内容。答えは `teacher-12.md`） |
| 20分 | 物語と説明（辞書で数える、いちばん多いものを見つける、matplotlib） |
| 50分 | 実習：ステージ1〜3 |
| 10分 | 振り返り |

## 準備（授業の前に）

- ターミナルで進める学生がいる場合、**前の回のうちに matplotlib を入れておく**よう伝える（`python3 -m pip install matplotlib`）。学校のネットワークやパソコンの権限で入れられないことがある。入れられない学生は、ステージ3だけ Colab で進めさせる
- matplotlib は、この本で標準ライブラリ以外を使う唯一の場所

## ねらい

- 第11回の CSV の読み込みと、第4回の辞書・第7回の数え方を組み合わせる回
- 「数えるのはコンピューター、考えるのは人」。振り返りの問1で、レポートから何が言えるかを話し合う時間を取れるとよい

## データ

`week.csv` は31件（月〜金）。品ごとの数は curry 9、ramen 6、salad 4、soup 7、sandwich 5 で、売り上げは178ドル。いちばん多い品が並ばないように作ってある。

## チェックのしくみ

- ステージ1は `orders` を、ステージ2は `week.csv` を別のデータに変えて動かす。`week.csv` は確かめたあと元に戻す
- ステージ3は、`plt.bar` を呼んでいるか、`report.png` が PNG としてできているか、`Saved: report.png` と表示したかを確かめる。グラフの中身（棒の高さ）までは確かめない。机間指導で画像を見せてもらう
- matplotlib が入っていないと、入れ方を案内する

## つまずきやすいところ

- 辞書を 0 で用意せずに `counts[item] = counts[item] + 1` をして KeyError
- `best` を見つけるくり返しの中で `most` を更新し忘れ、最後の品より多いものが選ばれる
- `import matplotlib.pyplot as plt` の綴り間違い（`matplotlib.pyplt` など）で ModuleNotFoundError。「matplotlib が入っていない」と区別させる
- Colab で `plt.show()` のあとに `plt.savefig()` を書くと、空の画像が保存される。`savefig` を先に書く

## 第14回の冒頭で使う小テスト

**問1** 次のコードを実行すると、最後に何が表示されますか。

```python
counts = {"tea": 0, "coffee": 0}
for item in ["tea", "coffee", "tea"]:
    counts[item] = counts[item] + 1
print(counts)
```

**問2** 次のコードを実行すると、何が表示されますか。

```python
counts = {"tea": 2, "coffee": 5, "juice": 3}
best = ""
most = 0
for item in counts:
    if counts[item] > most:
        best = item
        most = counts[item]
print(best)
```

**問3** `import matplotlib.pyplot as plt` の `as plt` は、何のために書いていますか。

**答え**

1. `{'tea': 2, 'coffee': 1}`
2. `coffee`
3. 長い名前を、このファイルの中では `plt` と短く呼ぶため

## 合言葉

ステージ1は `chart`、ステージ2は `ribbon`、ステージ3は `crayon`。
