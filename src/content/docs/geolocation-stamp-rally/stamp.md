---
title: "3-1 近づいたらスタンプを押す"
description: "チェックポイントに一定の距離まで近づいたかを判定するfindArrivedCheckpointsを書き、スタンプが押されるようにします。これまでに書いた関数の組み合わせ方、配列のfilter、判定の半径の決め方を学び、geo.jsを完成させます。"
sidebar:
  order: 301
---

いよいよスタンプラリーの心臓部です。これまでに書いた関数を組み合わせて、**チェックポイントに近づくとスタンプが押される**ようにします。この節で、`geo.js` は完成です。

---

## この節で書く関数

| 関数 | 役割 |
|---|---|
| `findArrivedCheckpoints(position, checkpoints, radius, stamped)` | いまの位置で、新しく着いたチェックポイントを探して返す |

受け取るものは4つです。

| 引数 | 中身 | 例 |
|---|---|---|
| `position` | いまの位置 | `{ lat: 35.7154, lng: 139.7757, accuracy: 8, time: ... }` |
| `checkpoints` | チェックポイントの配列（`checkpoints.json` の `checkpoints`） | `[{ id: 'station', name: '上野駅 公園口', ... }, ...]` |
| `radius` | 何m以内なら着いたとするか（`checkpoints.json` の `radius`） | `30` |
| `stamped` | 押したスタンプ。チェックポイントの `id` と、押した時刻の組 | `{ station: 1765678471234 }` |

返すのは、**新しく着いたチェックポイントの配列**です。着いたものがなければ、空の配列 `[]` を返します。`app.js` は、返ってきたチェックポイントのスタンプを押し、保存し、「○○に到着！」のお知らせを出します。

---

## いまの状態を確かめる

テンプレートの `findArrivedCheckpoints` は、いつも空の配列を返します。

```js title="geo.js"
function findArrivedCheckpoints(position, checkpoints, radius, stamped) {
  return [];
}
```

デモモードで確かめてみましょう。`http://127.0.0.1:5500/?demo` を開き、**デモモードではじめる** を押してから、地図の「美」のチェックポイントの印をクリックします。デモモードでは、印をクリックすると、その場所が現在地になります。

青い点はチェックポイントに重なり、スタンプ台紙にも「あと 0m」のように表示されます。それでもスタンプは押されません。「着いた」と判断する関数が、まだ空欄だからです。

---

## 着いたかどうかの条件

チェックポイントに「新しく着いた」といえるのは、次の3つがすべて当てはまるときです。

1. いまの位置の誤差が小さい（`isAccurateEnough` が `true`）
2. そのチェックポイントのスタンプを、まだ押していない
3. いまの位置からチェックポイントまでの距離が、半径以内

1つ目は、どのチェックポイントにも共通の条件です。2つ目と3つ目は、チェックポイントごとに確かめます。

---

## `findArrivedCheckpoints` を書く

`geo.js` の `findArrivedCheckpoints` を、次のように書き換えます。

```js title="geo.js"
function findArrivedCheckpoints(position, checkpoints, radius, stamped) {
  // 誤差が大きいときは、誤って到着と判定しないよう何も返さない
  if (!isAccurateEnough(position.accuracy)) return [];

  return checkpoints.filter((checkpoint) => {
    if (stamped[checkpoint.id]) return false; // 押したスタンプは対象外
    const distance = distanceInMeters(position.lat, position.lng, checkpoint.lat, checkpoint.lng);
    return distance <= radius;
  });
}
```

### 1つ目の条件: 誤差が大きいときは何も返さない

```js
  if (!isAccurateEnough(position.accuracy)) return [];
```

`!` は「〜ではない」という意味の記号です。「誤差が小さくなければ、空の配列を返して終わる」という意味になります。「2-3 精度と誤差に向き合う」で書いた `isAccurateEnough` を、ここで使っています。

このように、条件に合わないときに最初に `return` して関数を終わらせる書き方を、**早期リターン**といいます。残りの処理を「誤差が小さいとき」だけに絞れるので、読みやすくなります。

### 2つ目・3つ目の条件: `filter` で絞り込む

```js
  return checkpoints.filter((checkpoint) => {
    ...
  });
```

`filter`（フィルター）は、配列から条件に合うものだけを取り出して、新しい配列を作る仕組みです。渡した関数が、配列の要素1つずつに対して呼ばれます。関数が `true` を返した要素だけが、新しい配列に残ります。

```mermaid
flowchart LR
    A["checkpoints<br/>駅・美・博・動・池"] --> F{"filter<br/>1つずつ確かめる"}
    F -- "true" --> B["新しい配列<br/>美"]
    F -. "false" .-> X["取り除く<br/>駅・博・動・池"]
```

関数の中身を見てみましょう。

```js
    if (stamped[checkpoint.id]) return false; // 押したスタンプは対象外
```

`stamped` には、押したスタンプの `id` と時刻が入っています。たとえば `stamped['station']` は、駅のスタンプを押していればその時刻、押していなければ `undefined`（何もない）になります。時刻が入っていれば、もう押したので `false` を返して取り除きます。

```js
    const distance = distanceInMeters(position.lat, position.lng, checkpoint.lat, checkpoint.lng);
    return distance <= radius;
```

「2-4 距離を計算する」で書いた `distanceInMeters` で距離を求め、半径以内なら `true`、外なら `false` を返します。

これで、「まだ押していなくて、半径以内にある」チェックポイントだけが残った配列が返ります。

---

## 動かしてみる

### デモモードで試す

保存して、`http://127.0.0.1:5500/?demo` を開き直します。**デモモードではじめる** を押し、地図の「美」のチェックポイントの印をクリックしてください。

「国立西洋美術館 に到着！」のお知らせが出て、スタンプが押されれば成功です。地図の印も赤に変わります。

チェックポイントから離れた場所をクリックしても、スタンプは押されません。地図を拡大すると、チェックポイントの周りに半径30mの薄い緑の円が見えます。円の中をクリックしたときだけ押されることを確かめてください。

### Sensors で試す

デモモードは `findArrivedCheckpoints` を通りますが、位置は `app.js` が作っています。最後に、本物の位置情報の仕組みでも確かめます。

1. `http://127.0.0.1:5500/` を開き、開発者ツールの Sensors で緯度 `35.7100`、経度 `139.7740` にする
2. **スタンプラリーをはじめる** を押す
3. Sensors の位置を、次の表の座標に順に変えていく

| チェックポイント | 緯度 | 経度 |
|---|---|---|
| 上野駅 公園口 | `35.71414` | `139.77412` |
| 国立西洋美術館 | `35.71538` | `139.77573` |
| 東京国立博物館 | `35.71880` | `139.77600` |
| 上野動物園 表門 | `35.71645` | `139.77143` |
| 不忍池 弁天堂 | `35.71214` | `139.77115` |

位置を変えるたびにスタンプが押され、5つ目で「ゴール！」と表示されます。ページを再読み込みしても、押したスタンプは残っています。

記録を消して最初からやり直すときは、画面下の **記録を消して最初からやり直す** を押します。

---

## 判定の半径を決める

判定の半径は、`checkpoints.json` の `radius` で決めています。テンプレートでは30mです。

```json title="checkpoints.json"
  "radius": 30,
```

半径は、広すぎても狭すぎても困ります。

| 半径 | 起きること |
|---|---|
| 狭すぎる（例: 10m） | 誤差のせいで、チェックポイントの目の前にいても押されないことがある |
| 広すぎる（例: 100m） | チェックポイントが見えないうちに押されてしまう。隣のチェックポイントとまとめて押されることもある |

次のことを目安に決めてください。

- **精度の上限（50m）とのバランス**: 誤差が数十mある前提なので、半径をあまり小さくすると判定されにくくなる
- **チェックポイントの大きさ**: 大きな建物の場合、座標を建物の中心にすると、入り口に立っても30m以上離れていることがある。座標を入り口に合わせるか、半径を広げる
- **チェックポイント同士の間隔**: 2つのチェックポイントの円が重ならないようにする

テンプレートの30mは、「入り口の前に立てば押される」くらいの広さです。自分の町で歩いてみて、押されるのが早すぎたり遅すぎたりしたら調整してください。

---

## 完成版と比べる

これで `geo.js` の関数がすべて書き終わりました。`http://127.0.0.1:5500/` が、`finish/` の完成版と同じように動くことを確かめてください。

完成版の `finish/geo.js` と見比べてみましょう。VS Codeでは、2つのファイルの違いを並べて表示できます。

1. ファイルの一覧で `geo.js` を右クリックし、**比較対象の選択**（Select for Compare）を選ぶ
2. `finish/geo.js` を右クリックし、**選択項目と比較**（Compare with Selected）を選ぶ

違いがコメントの書き方くらいなら、完成です。

最後に、コミットしておきましょう。

```bash
git add geo.js
git commit -m "geo.js を完成させる"
```

---

## この節で書いた `geo.js`

```js title="geo.js（この節で書いた部分）"
function findArrivedCheckpoints(position, checkpoints, radius, stamped) {
  // 誤差が大きいときは、誤って到着と判定しないよう何も返さない
  if (!isAccurateEnough(position.accuracy)) return [];

  return checkpoints.filter((checkpoint) => {
    if (stamped[checkpoint.id]) return false; // 押したスタンプは対象外
    const distance = distanceInMeters(position.lat, position.lng, checkpoint.lat, checkpoint.lng);
    return distance <= radius;
  });
}
```

---

## この節のまとめ

- 「新しく着いた」は、誤差が小さい・まだ押していない・半径以内、の3つがそろったとき
- 共通の条件は早期リターンで先に確かめ、チェックポイントごとの条件は `filter` で絞り込む
- これまでに書いた `isAccurateEnough` と `distanceInMeters` を組み合わせて使う
- 判定の半径は、精度の上限、チェックポイントの大きさ、チェックポイント同士の間隔を考えて決める

---

`geo.js` が完成しました。次の節では、`checkpoints.json` を書き換えて、自分の町のスタンプラリーにします。
