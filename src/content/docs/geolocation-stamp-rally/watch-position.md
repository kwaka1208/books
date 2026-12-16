---
title: "2-2 位置を追いかける"
description: "歩いて移動する利用者の位置を、watchPositionで追いかけ続けます。getCurrentPositionとの違い、追跡を止めるclearWatch、位置が届く間隔と電池の持ち、オプションの決め方を学びます。"
sidebar:
  order: 202
---

前の節「現在地を取得する」で、ボタンを押すと地図に現在地が表示されるようになりました。ただし、位置を調べるのは**ボタンを押したときの1回だけ**です。

スタンプラリーでは、利用者が歩くにつれて位置が変わります。この節では、位置を**追いかけ続ける**ように書き換えます。

---

## この節で書く関数

| 関数 | 役割 |
|---|---|
| `startWatching` | 1回だけ調べる書き方から、追いかけ続ける書き方に変える |
| `stopWatching` | 追いかけるのをやめる |

---

## 1回だけでは足りないことを確かめる

まず、いまの状態で困ることを確かめておきましょう。

1. 開発者ツールの **Sensors** で、**Location** を `Other…` にし、緯度 `35.7100`、経度 `139.7740` を入力する
2. ページを再読み込みし、「スタンプラリーをはじめる」ボタンを押す。地図に青い点が表示される
3. Sensors の緯度を `35.7130` に変える（北へ300mほど移動したことになる）

青い点は動きません。位置を調べたのはボタンを押したときの1回だけなので、そのあと位置が変わっても、ページは気づかないのです。

もう一度調べるにはボタンを押し直す必要がありますが、ボタンははじめに消えてしまいます。歩くたびにボタンを押してもらうのも現実的ではありません。位置が変わったら、自動で知らせてもらう仕組みが必要です。

---

## `watchPosition` を知る

位置が変わるたびに知らせてもらうには、`watchPosition`（ウォッチ・ポジション）を使います。watch は「見張る」という意味です。

```js
navigator.geolocation.watchPosition(位置がわかったときの関数, 失敗したときの関数, オプション);
```

渡すものは、`getCurrentPosition` とまったく同じです。違うのは、関数が呼ばれる回数です。

| | `getCurrentPosition` | `watchPosition` |
|---|---|---|
| 位置がわかったときの関数 | 1回だけ呼ばれる | 位置が変わるたびに、何度でも呼ばれる |
| 戻り値 | なし | 追跡の番号（あとで止めるときに使う） |
| 止め方 | 止める必要はない | `clearWatch` で止める |

```mermaid
sequenceDiagram
    participant P as geo.js
    participant B as ブラウザ
    P->>B: watchPosition(関数)
    B-->>P: 追跡の番号を返す
    Note over B: 位置を見張り続ける
    B->>P: 関数を呼ぶ（1回目の位置）
    B->>P: 関数を呼ぶ（位置が変わった）
    B->>P: 関数を呼ぶ（位置が変わった）
    P->>B: clearWatch(番号)
    Note over B: 見張るのをやめる
```

---

## `startWatching` を書き換える

`geo.js` の `startWatching` で、`getCurrentPosition` を `watchPosition` に変えます。あわせて、戻ってくる追跡の番号を `watchId` に入れておきます。

```js title="geo.js" del={2} ins={3}
function startWatching(onPosition, onError) {
  navigator.geolocation.getCurrentPosition(
  watchId = navigator.geolocation.watchPosition(
    (position) => {
      onPosition({
        lat: position.coords.latitude,
        lng: position.coords.longitude,
        accuracy: position.coords.accuracy,
        time: position.timestamp,
      });
    },
```

変えたのは1行だけです。位置を受け取る関数も、失敗したときの関数も、そのまま使えます。

`watchId` は、`geo.js` の上のほうで用意してある変数です。

```js title="geo.js"
// watchPosition が返す番号。追跡を止めるときに使う
let watchId = null;
```

関数の外で用意しているのは、あとで書く `stopWatching` からも使うためです。関数の中で `let` を使って用意すると、その関数の中でしか使えません。

### 動かしてみる

保存して、先ほどと同じ手順で試します。

1. Sensors の位置を緯度 `35.7100`、経度 `139.7740` に戻す
2. ページを再読み込みし、ボタンを押す
3. Sensors の緯度を `35.7130` に変える

今度は、ボタンを押し直さなくても**青い点が北へ動きます**。続けて、経度を `139.7760` に変えるなど、いろいろな場所に動かしてみてください。そのたびに青い点がついてきます。

画面の上のお知らせの「誤差 約○m」も、位置が届くたびに書き換わっています。`app.js` は、位置を受け取るたびに地図とお知らせを描き直すように作ってあるからです。

:::tip[デモモードとの違い]
URLの末尾に `?demo` を付けたデモモードでも、地図をクリックすると青い点が動きます。ただし、デモモードは `geo.js` を通らず、`app.js` が自分で位置を作っています。`geo.js` が正しく動いているかを確かめるときは、デモモードではなく、Sensors で位置を変えて試してください。
:::

---

## 追いかけるのをやめる

`watchPosition` は、止めるまで位置を見張り続けます。スマートフォンでは、GPSを使い続けるので電池を多く使います。また、必要のないときまで位置を調べ続けるのは、利用者にとって気持ちのよいものではありません。

**使い終わったら止める**。位置情報を追いかけるアプリでは、これを必ずセットで考えます。

### `stopWatching` を書く

追跡を止めるには、`clearWatch` に追跡の番号を渡します。`geo.js` の `stopWatching` を、次のように書き換えます。

```js title="geo.js"
function stopWatching() {
  if (watchId !== null) {
    navigator.geolocation.clearWatch(watchId);
    watchId = null;
  }
}
```

- `watchId !== null` で、追跡中かどうかを確かめています。まだ始めていないのに止めようとしても、何もしません
- 止めたら `watchId` を `null` に戻し、「いまは追跡していない」状態にしておきます

### どこで止めているか

`app.js` を「stopWatching」で検索してみてください。次の1行が見つかります。

```js title="app.js"
  // ページを離れるときは、追跡を止める（geo.js の stopWatching）
  window.addEventListener('pagehide', stopWatching);
```

`pagehide` は、ページを閉じたり、別のページへ移動したりするときに起きる**イベント**（出来事）です。そのときに `stopWatching` を呼ぶようにしています。

反対に、ブラウザの「戻る」でこのページに戻ってきたときは、`pageshow` というイベントを使って、追跡を始め直すようにしています。

### 止まることを確かめる

ページを閉じると確かめようがないので、開発者ツールのコンソールから直接呼んでみます。

1. ボタンを押して追跡を始め、Sensors で位置を動かして青い点がついてくることを確かめる
2. 開発者ツールの **Console** タブで、`stopWatching()` と入力して `Enter` キーを押す
3. Sensors で位置を動かす

青い点が動かなくなれば成功です。追跡が止まり、位置が変わっても知らされなくなりました。確かめたら、ページを再読み込みして元に戻しておきましょう。

:::note
コンソールでは、ページのJavaScriptの関数を直接呼べます。`geo.js` で書いた関数は、どれもこうして呼んで確かめられます。たとえば `startWatching(console.log, console.log)` と入力すると、届いた位置がコンソールに次々と表示されます。試したあとは、ページを再読み込みしておきましょう。
:::

---

## 位置はいつ届くのか

`watchPosition` に渡した関数が、どのくらいの間隔で呼ばれるかは、**決まっていません**。ブラウザと端末が、位置が変わったと判断したときに呼びます。

- 歩いていると、数秒ごとに届くことが多い
- じっとしていると、しばらく届かないこともある
- 精度が良くなったとき（屋内から外に出たときなど）にも届く

「1秒ごとに位置をください」と指定することはできません。スタンプラリーでは、位置が届いたときに「着いたかどうか」を確かめれば十分なので、この仕組みで困ることはありません。

---

## オプションを追跡向けに見直す

前の節では、1回だけ調べる前提でオプションを決めました。追いかけ続ける場合に合わせて、見直します。

```js title="geo.js" del={5} ins={6}
    },
    {
      enableHighAccuracy: true, // できるだけ正確な位置を求める（GPSを使う）
      timeout: 20000, // 20秒以内に位置がわからなければ TIMEOUT にする
      maximumAge: 0, // 前に調べた位置を使い回さない
      maximumAge: 5000, // 5秒以内に調べた位置なら使い回してよい
    },
```

| オプション | 追跡するときの意味 | ここでの値 |
|---|---|---|
| `enableHighAccuracy` | できるだけ正確な位置を求めるか | `true`（そのまま） |
| `timeout` | 1回の位置がわかるまで何ミリ秒待つか | `20000`（そのまま） |
| `maximumAge` | 何ミリ秒前までに調べた位置なら使ってよいか | `5000`（5秒） |

### `maximumAge` を5秒にする理由

`maximumAge: 0` は「毎回、新しく調べた位置しか使わない」という指定です。正確ですが、そのぶん端末は頑張って位置を調べ続けます。

歩く速さは1秒に1mほどです。5秒前の位置でも、ずれは5mほどで、判定の半径（30m）に比べれば小さな差です。そこで、5秒以内の位置なら使い回してよいことにして、端末の負担を少し減らします。

### 追跡中の `timeout`

`watchPosition` でも、位置がわかるまでに `timeout` の時間がかかると、失敗したときの関数が `TIMEOUT` で呼ばれます。ただし、**追跡そのものは続きます**。屋内から外に出るなどして位置がわかれば、また位置が届くようになります。

前の節で `errorMessage` を書いたとき、`TIMEOUT` だけ `level` を `'warning'`（黄色）にしたのは、このためです。「失敗したので終わり」ではなく、「待てば直るかもしれない」状態だからです。

一方、`PERMISSION_DENIED`（許可されなかった）のときは、追跡は止まります。こちらは利用者が設定を変えない限り直らないので、`'error'`（赤）にしています。

---

## 画面を消すと追跡は止まる

スマートフォンで試すと、もう1つ大切なことに気づきます。**画面を消したり、別のアプリに切り替えたりすると、位置は届かなくなります**。

これは、ブラウザで動くアプリの限界です。電池とプライバシーを守るため、見えていないページが位置を調べ続けることは、ふつうできません。画面を付けてページに戻ると、また位置が届くようになります。

スタンプラリーで遊ぶ人には、次のように伝えておくとよいでしょう。

- チェックポイントに着いたら、画面を付けてページを開く
- ページを開いていれば、近づいたときにスタンプが押される

:::note
ずっと画面を付けたままにしておきたい場合は、画面が自動で消えるのを防ぐ **Screen Wake Lock API** という仕組みもあります。ただし、そのぶん電池を多く使います。この本では扱いませんが、発展として調べてみてください。
:::

---

## この節で書いた `geo.js`

この節で書き換えた2つの関数です。前の節で書いた `checkGeolocationSupport` と `errorMessage` は、そのままです。

```js title="geo.js（この節で書いた部分）"
function startWatching(onPosition, onError) {
  watchId = navigator.geolocation.watchPosition(
    (position) => {
      onPosition({
        lat: position.coords.latitude,
        lng: position.coords.longitude,
        accuracy: position.coords.accuracy,
        time: position.timestamp,
      });
    },
    (error) => {
      onError(errorMessage(error));
    },
    {
      enableHighAccuracy: true, // できるだけ正確な位置を求める（GPSを使う）
      timeout: 20000, // 20秒以内に位置がわからなければ TIMEOUT にする
      maximumAge: 5000, // 5秒以内に調べた位置なら使い回してよい
    },
  );
}

function stopWatching() {
  if (watchId !== null) {
    navigator.geolocation.clearWatch(watchId);
    watchId = null;
  }
}
```

---

## この節のまとめ

- 位置を追いかけ続けるには `watchPosition` を使う。位置が変わるたびに、渡した関数が呼ばれる
- `watchPosition` は追跡の番号を返す。`clearWatch` にその番号を渡すと追跡が止まる。使い終わったら必ず止める
- 位置が届く間隔は決まっていない。届いたときに判定すればよい
- 追跡中の `TIMEOUT` は「待てば直るかもしれない」状態。追跡は続く
- 画面を消したり別のアプリに切り替えたりすると、位置は届かなくなる

---

次の節では、届いた位置の誤差が大きいときに、スタンプの判定をしないようにします。
