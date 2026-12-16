---
title: "2-1 現在地を取得する"
description: "ブラウザのGeolocation APIで現在地を取得し、テンプレートの地図に表示します。geo.jsに、位置情報が使える環境かの確認、現在地の取得、うまくいかないときのメッセージの3つを書き、許可のダイアログと拒否されたときの対応を学びます。"
sidebar:
  order: 201
---

いよいよ位置情報を扱うコードを書きます。この節では `geo.js` に3つの関数を書き、ボタンを押すと**地図に現在地が表示される**ところまで進めます。

スタンプラリーの「いまどこにいるか」を知る部分は、すべてこの節の内容が土台になります。

---

## この節で書く関数

`geo.js` の「ここを書く」のうち、この節では次の3つを書きます。

| 関数 | 役割 |
|---|---|
| `startWatching` | 現在地を調べて、`app.js` に知らせる |
| `errorMessage` | うまくいかなかったとき、利用者に伝えるメッセージを作る |
| `checkGeolocationSupport` | そもそも位置情報が使える環境かを確かめる |

まず、いまの状態を確かめておきましょう。「1-2 テンプレートから自分のリポジトリを作る」で作った自分のリポジトリの `index.html` をLive Serverで開き、「スタンプラリーをはじめる」ボタンを押します。

```
geo.js の startWatching をまだ書いていません。
```

このお知らせが出れば準備完了です。このお知らせは、テンプレートの `startWatching` に仮に書いてあるものです。この節で中身を書くと消えます。

:::caution
位置情報は、**https のページか、自分のパソコンの中（localhost）のページでしか使えません**。アドレスバーが `http://127.0.0.1:5500/` のように表示されていることを確かめてください。`index.html` をダブルクリックして `file:///` で開くと、うまく動きません。
:::

---

## Geolocation API を知る

ブラウザには、位置情報を扱うための仕組み **Geolocation API**（ジオロケーション API）が用意されています。API（エーピーアイ）は、プログラムから機能を呼び出すための窓口のことです。

Geolocation API は `navigator.geolocation` という名前で使えます。現在地を1回だけ調べるには、`getCurrentPosition`（ゲット・カレント・ポジション）を使います。

```js
navigator.geolocation.getCurrentPosition(位置がわかったときの関数);
```

ポイントは、**関数を渡している**ことです。

現在地を調べるには、少し時間がかかります。GPSの電波を受け取ったり、周りのWi-Fiの情報を調べたりするためです。そこで「調べ終わったら、この関数を呼んでね」と、あとで呼んでほしい関数を渡しておきます。このような関数を**コールバック関数**と呼びます。

```mermaid
sequenceDiagram
    participant P as geo.js
    participant B as ブラウザ
    participant U as 利用者
    P->>B: getCurrentPosition(関数)
    B->>U: 位置情報の利用を許可しますか？
    U->>B: 許可する
    Note over B: GPSやWi-Fiで<br/>現在地を調べる
    B->>P: 渡しておいた関数を呼ぶ
```

---

## 現在地を調べてみる

`geo.js` を開き、`startWatching` を探します。

```js title="geo.js"
function startWatching(onPosition, onError) {
  onError({ message: 'geo.js の startWatching をまだ書いていません。', level: 'warning' });
}
```

中身を消して、次のように書き換えます。

```js title="geo.js" del={2} ins={3-5}
function startWatching(onPosition, onError) {
  onError({ message: 'geo.js の startWatching をまだ書いていません。', level: 'warning' });
  navigator.geolocation.getCurrentPosition((position) => {
    console.log(position);
  });
}
```

`(position) => { ... }` は、**アロー関数**という関数の書き方です。`function (position) { ... }` と書くのと、ここでは同じ意味です。位置がわかると、この関数が呼ばれ、引数 `position` に結果が入ってきます。まずは中身を見るため、`console.log` で開発者ツールのコンソールに出力します。

:::note
関数の名前は `startWatching`（追跡を始める）ですが、この節ではまだ1回だけ調べます。歩くにつれて位置を追いかけ続けるようにするのは、次の節「位置を追いかける」です。
:::

### 動かしてみる

保存してページを再読み込みし、ボタンを押します。アドレスバーの近くに、確認のダイアログが表示されます。

```
127.0.0.1:5500 が次の許可を求めています
  現在地の情報
  [ 許可しない ]  [ アクセスを毎回許可する ]  [ 今回のみ許可 ]
```

**「今回のみ許可」**または**「アクセスを毎回許可する」**を選んでください。ダイアログの文言は、ブラウザやバージョンによって少しずつ違います。

`F12` キー（macOSでは `Command` + `Option` + `I`）で開発者ツールを開き、**Console** タブを見ます。

```
GeolocationPosition {coords: GeolocationCoordinates, timestamp: 1765678471234}
```

`GeolocationPosition` という形のデータが届いています。左の三角をクリックして開くと、中に `coords`（座標）と `timestamp`（時刻）が入っているのがわかります。

`coords` の中で、この本で使うのは次の3つです。

| 名前 | 意味 | 例 |
|---|---|---|
| `latitude` | 緯度（度） | `35.71538` |
| `longitude` | 経度（度） | `139.77573` |
| `accuracy` | 精度。誤差の半径（メートル） | `12` |

`timestamp` は、位置を調べた時刻です。1970年1月1日からの経過時間をミリ秒で表した数字です。

:::tip[位置を擬似的に変える]
パソコンの位置は、Wi-Fiの情報などから推測されるため、実際の場所とずれることがあります。「1-2 テンプレートから自分のリポジトリを作る」で紹介したように、Chromeの開発者ツールの **Sensors** で位置を設定できます。テンプレートのチェックポイントは上野公園にあるので、**Location** で `Other…` を選び、緯度 `35.7100`、経度 `139.7740`（上野公園の南）を入力しておくと、このあとの節も試しやすくなります。
:::

---

## `app.js` に現在地を知らせる

コンソールに出すだけでは、画面は変わりません。調べた位置を、画面と地図を受け持つ `app.js` に知らせます。

`startWatching` の引数 `onPosition` は、`app.js` から渡された「位置がわかったら呼んでほしい関数」です。`app.js` は、位置を次の形で受け取るように作ってあります。

```js
{ lat: 緯度, lng: 経度, accuracy: 精度, time: 時刻 }
```

そこで、届いた `position` から値を取り出し、この形にまとめて `onPosition` に渡します。

```js title="geo.js" del={3} ins={4-9}
function startWatching(onPosition, onError) {
  navigator.geolocation.getCurrentPosition((position) => {
    console.log(position);
    onPosition({
      lat: position.coords.latitude,
      lng: position.coords.longitude,
      accuracy: position.coords.accuracy,
      time: position.timestamp,
    });
  });
}
```

ブラウザが用意した `position` をそのまま渡さず、わざわざ形を変えているのには理由があります。`app.js` が「`lat` `lng` `accuracy` `time` の4つだけ」を受け取る約束にしておけば、ブラウザの細かな仕組みを知らなくても済みます。デモモードで地図をクリックしたときも、`app.js` は同じ形の位置を作って使っています。

保存して再読み込みし、ボタンを押してみましょう。

- 地図に、現在地を表す**青い点**と、その周りの**薄い青の円**が表示される
- 画面の上に「現在地を確認しています（誤差 約○m）」と表示される

青い円は、精度（`accuracy`）の範囲です。

### 精度の読み方

`accuracy` は「この位置は、半径○mくらいの範囲のどこか」という意味です。「1-1 位置情報のしくみ（緯度・経度と精度）」で説明したとおり、位置には必ず誤差があります。

- 屋外でGPSが使えるスマートフォン: 数m〜十数m
- 屋内や、Wi-Fiの情報だけで推測するパソコン: 数十m〜数百m以上

開発者ツールの Sensors で位置を設定している場合、精度はとても小さな値になります。本物の精度を見たいときは、Location を `No override` に戻してから試してください。

精度は、スタンプの判定で重要になります。誤差が200mもあるのに「30m以内に着いた」と判定したら、まだ着いていないのにスタンプが押されてしまうかもしれません。この問題は、「2-3 精度と誤差に向き合う」で扱います。

---

## 許可のダイアログについて知っておく

位置情報は、住んでいる場所や行動がわかってしまう大切な情報です。そのためブラウザは、Webページが勝手に位置を調べられないよう、**必ず利用者に許可を求めます**。

| 選んだもの | その後の動き |
|---|---|
| 許可する（毎回・今回のみ） | 位置を調べられる。「今回のみ」の場合は、次に開いたときにもう一度確認される |
| 許可しない | 位置を調べられない。同じページでは、確認のダイアログが出なくなることが多い |

テンプレートでは、ページを開いた瞬間ではなく、**「スタンプラリーをはじめる」ボタンを押したときに初めて位置情報を使う**ようにしています。ボタンの上には「位置情報は、この画面の中だけで使います。どこにも送信しません。」という説明も置いています。

ページを開いたとたんに確認のダイアログが出ると、利用者は「なぜ位置情報が必要なのか」がわからないまま判断することになり、驚いて拒否してしまいがちです。**何のために位置を使うかがわかる操作をきっかけにする**のが、位置情報を使うアプリの作法です。

---

## うまくいかないときのメッセージを作る

いまのコードは、うまくいったときのことしか考えていません。試しに、許可のダイアログで「許可しない」を選んでみてください。

アドレスバーの左にあるアイコンをクリックすると、このページの位置情報の設定を変えられます。「位置情報」をオフ（ブロック）にしてから、ページを再読み込みしてボタンを押します。

「現在地を取得しています…」と表示されたまま、何も起きなくなります。利用者からすると、なぜ動かないのかがわかりません。失敗したときにも、理由を伝えるようにしましょう。

### 失敗したときの関数を渡す

`getCurrentPosition` には、2つ目の引数として**失敗したときに呼ばれる関数**を渡せます。`startWatching` を次のように書き換えます。

```js title="geo.js" ins={11-13}
function startWatching(onPosition, onError) {
  navigator.geolocation.getCurrentPosition(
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
  );
}
```

引数が増えて長くなったので、改行の位置も変えています。かっこの対応に気をつけてください。

失敗すると、2つ目の関数が呼ばれ、引数 `error` に失敗の情報が入ってきます。それを `errorMessage` 関数でメッセージに変え、`onError` で `app.js` に知らせます。`app.js` は、受け取ったメッセージを画面の上に表示します。

### 失敗の種類を見分ける

次に、`errorMessage` 関数を書きます。失敗の理由は `error.code` に入っていて、3種類あります。

| 名前 | 値 | 起きる場面 |
|---|---|---|
| `PERMISSION_DENIED` | `1` | 利用者が許可しなかった。または、端末の設定でブラウザに位置情報が許可されていない |
| `POSITION_UNAVAILABLE` | `2` | 許可はされたが、現在地がわからなかった（電波が届かない、位置情報サービスがオフなど） |
| `TIMEOUT` | `3` | 決めた時間内に現在地がわからなかった（時間の決め方は、この節の最後で説明します） |

`geo.js` の `errorMessage` を探し、次のように書き換えます。

```js title="geo.js"
function errorMessage(error) {
  if (error.code === error.PERMISSION_DENIED) {
    return {
      message: '位置情報の利用が許可されていません。ブラウザや端末の設定で、このページの位置情報を許可してから再読み込みしてください。',
      level: 'error',
    };
  }
  if (error.code === error.POSITION_UNAVAILABLE) {
    return {
      message: '現在地がわかりませんでした。屋外に出るか、端末の位置情報サービスがオンになっているか確認してください。',
      level: 'error',
    };
  }
  if (error.code === error.TIMEOUT) {
    return {
      message: '現在地の取得に時間がかかっています。しばらく待つか、空の見える場所へ移動してみてください。',
      level: 'warning',
    };
  }
  return { message: '現在地を取得できませんでした。', level: 'error' };
}
```

この関数は、`message`（伝える文）と `level`（深刻さ）の2つを返します。`app.js` は `level` によって、お知らせの色を変えます。

| `level` | 意味 | 色 |
|---|---|---|
| `'error'` | このままでは続けられない | 赤 |
| `'warning'` | 待ったり場所を変えたりすれば直るかもしれない | 黄 |

メッセージは、「何が起きたか」に加えて**「利用者が次に何をすればよいか」**まで書くと親切です。屋外で遊ぶ人は、開発者ツールを開いて原因を調べたりはできません。

`error.code === error.PERMISSION_DENIED` は、`error.code === 1` と書いても同じ意味です。ただ、数字の `1` だけでは何のことかわからないので、名前で比べています。

### 失敗を試してみる

失敗のメッセージが正しく出るか、わざと失敗させて確かめます。

- **許可しない場合**: アドレスバーの左のアイコンから「位置情報」をブロックし、再読み込みしてボタンを押す。赤いお知らせが出れば成功
- **現在地がわからない場合**: 開発者ツールの **Sensors** で、**Location** を `Location unavailable` にして、再読み込みしてボタンを押す

確かめたら、どちらも元の設定に戻しておきましょう。

---

## 位置情報が使える環境か確かめる

古いブラウザや、`file:///` で開いたページなど、そもそも位置情報の機能が使えない場合もあります。`app.js` は、位置を調べる前に `checkGeolocationSupport` を呼び、問題がないかを確かめるように作ってあります。

`geo.js` の `checkGeolocationSupport` を、次のように書き換えます。

```js title="geo.js"
function checkGeolocationSupport() {
  if (!('geolocation' in navigator)) {
    return 'このブラウザは位置情報に対応していません。';
  }
  // 位置情報は https か localhost のページでしか使えない
  if (!window.isSecureContext) {
    return '位置情報を使うには、https のページで開いてください。';
  }
  return null;
}
```

- `'geolocation' in navigator` は、ブラウザに `navigator.geolocation` があるかどうかを調べる書き方です
- `window.isSecureContext` は、いまのページが「安全な接続」で開かれているかを表します。https のページや localhost のページなら `true` になります

問題があればその理由を、なければ `null`（何もない、という意味の値）を返します。`app.js` は、理由が返ってきたらそれを赤いお知らせで表示し、位置を調べるのをやめます。

`file:///` で開いたときにメッセージが出るか、試してみてもよいでしょう。ただし、テンプレートは `checkpoints.json` を読み込むため、`file:///` で開くとその前の段階で別のお知らせが出ることがあります。

---

## 一度拒否したあとに許可し直す

一度「許可しない」を選ぶと、同じページではダイアログが出なくなることが多く、利用者が自分で設定を戻す必要があります。スタンプラリーを人に遊んでもらうときによく聞かれるので、戻し方を知っておきましょう。

| 環境 | 戻し方 |
|---|---|
| パソコンのChrome | アドレスバーの左のアイコン → 「位置情報」をオンにして、ページを再読み込み |
| AndroidのChrome | アドレスバーの左のアイコン → 「権限」 → 「位置情報」を許可 |
| iPhone・iPadのSafari | アドレスバーの左の「ぁあ」などのアイコン → 「Webサイトの設定」 → 「位置情報」を「確認」または「許可」 |

さらにスマートフォンでは、**端末の設定でブラウザ自体に位置情報が許可されているか**も確認が必要です。

- iPhone・iPad: 「設定」アプリ → 「プライバシーとセキュリティ」 → 「位置情報サービス」がオンになっているか、その中の「SafariのWebサイト」が「使用中のみ」などになっているか
- Android: 「設定」アプリ → 「位置情報」がオンになっているか、Chromeに位置情報の権限があるか

:::note
メニューの名前や場所は、OSやブラウザのバージョンによって変わります。見つからないときは、「（機種名やブラウザ名） 位置情報 許可」で検索してみてください。
:::

---

## 調べ方を指定する（オプション）

`getCurrentPosition` には、3つ目の引数として**オプション**を渡せます。位置をどのように調べるかを指定するものです。`startWatching` に追加します。

```js title="geo.js" ins={14-18}
function startWatching(onPosition, onError) {
  navigator.geolocation.getCurrentPosition(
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
      maximumAge: 0, // 前に調べた位置を使い回さない
    },
  );
}
```

| オプション | 意味 | ここでの値 |
|---|---|---|
| `enableHighAccuracy` | できるだけ正確な位置を求めるか | `true`（求める） |
| `timeout` | 何ミリ秒まで待つか。過ぎると `TIMEOUT` になる | `20000`（20秒） |
| `maximumAge` | 何ミリ秒前までに調べた位置なら使い回してよいか | `0`（使い回さない） |

`enableHighAccuracy` を `true` にすると、スマートフォンではGPSを使って正確な位置を求めようとします。そのぶん時間がかかり、電池も多く使います。スタンプラリーでは数十mの違いが大切なので、正確さを優先します。

`timeout` を指定しない場合、ブラウザは位置がわかるまで待ち続けます。屋内などで位置がなかなか決まらないときに、利用者を待たせ続けないよう、時間を決めておきます。

これらの値は、次の節「位置を追いかける」で、追跡に向いた値に見直します。

---

## この節で書いた `geo.js`

この節で書いた3つの関数です。うまく動かないときは、見比べてみてください。ほかの関数は、まだテンプレートのままです。

```js title="geo.js（この節で書いた部分）"
function checkGeolocationSupport() {
  if (!('geolocation' in navigator)) {
    return 'このブラウザは位置情報に対応していません。';
  }
  // 位置情報は https か localhost のページでしか使えない
  if (!window.isSecureContext) {
    return '位置情報を使うには、https のページで開いてください。';
  }
  return null;
}

function startWatching(onPosition, onError) {
  navigator.geolocation.getCurrentPosition(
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
      maximumAge: 0, // 前に調べた位置を使い回さない
    },
  );
}

function errorMessage(error) {
  if (error.code === error.PERMISSION_DENIED) {
    return {
      message: '位置情報の利用が許可されていません。ブラウザや端末の設定で、このページの位置情報を許可してから再読み込みしてください。',
      level: 'error',
    };
  }
  if (error.code === error.POSITION_UNAVAILABLE) {
    return {
      message: '現在地がわかりませんでした。屋外に出るか、端末の位置情報サービスがオンになっているか確認してください。',
      level: 'error',
    };
  }
  if (error.code === error.TIMEOUT) {
    return {
      message: '現在地の取得に時間がかかっています。しばらく待つか、空の見える場所へ移動してみてください。',
      level: 'warning',
    };
  }
  return { message: '現在地を取得できませんでした。', level: 'error' };
}
```

---

## この節のまとめ

- 位置情報は `navigator.geolocation` の `getCurrentPosition` で調べる。結果は、あとで呼ばれる関数（コールバック関数）で受け取る
- 緯度・経度・精度は `position.coords` に入っている。精度（`accuracy`）は誤差の半径で、位置には必ず誤差がある
- 位置情報は、利用者の許可がないと使えない。何のために使うかがわかるボタン操作をきっかけにする
- 失敗したときの関数も渡し、「何が起きたか」と「次に何をすればよいか」を利用者に伝える
- 位置情報は https か localhost のページでしか使えない

---

次の節では、歩くにつれて変わる位置を、追いかけ続けるようにします。
