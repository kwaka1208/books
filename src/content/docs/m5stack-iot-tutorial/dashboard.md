---
title: "ブラウザで見る"
description: "ブラウザからMQTTに接続し、M5Stackが送った測定値をダッシュボードに表示します。WebSocketでのMQTT接続、グラフ表示、GitHub Pagesでの公開、グループ全員の値を並べる表示を説明します。"
sidebar:
  order: 12
---

前の章で、M5Stack の測定値がブローカーに届くようになりました。この章では、それをブラウザで受け取って、見やすく並べる**ダッシュボード**を作ります。

この章と次の章では、M5Stack から少し離れて、JavaScript を書きます。書くのは `dashboard/iot.js` の関数2つです。

| 関数 | すること |
|---|---|
| `topicsToSubscribe` | どのトピックを購読するかを決める |
| `parseMessage` | 届いたメッセージのトピックと中身を読み解く |

---

## ブラウザからMQTTにつなぐ

### WebSocketでつなぐ

M5Stack は、ブローカーの1883番ポートに、MQTT で直接つないでいました。ところが、ブラウザの JavaScript には、この方法でつなぐ機能がありません。ブラウザから使えるのは、HTTP や、HTTP をもとにした **WebSocket** という通信方法に限られています。

そこで、ブラウザからは、**WebSocket の上で MQTT を話す**方法でつなぎます。多くのブローカーは、ふつうの MQTT と WebSocket の両方の入り口を用意しています。どちらの入り口から入っても、中は同じブローカーなので、M5Stack が送ったデータはブラウザに届きます。

```mermaid
flowchart LR
    M["M5Stack"] -- "MQTT<br/>（1883番ポート）" --> B["broker.hivemq.com"]
    B -- "WebSocket の上の MQTT<br/>（8884番ポート、暗号化あり）" --> D["ブラウザ"]
```

公開ブローカーの WebSocket の入り口は、次の URL です。

```text
wss://broker.hivemq.com:8884/mqtt
```

`wss://` は、暗号化した WebSocket という意味です。`https://` の WebSocket 版だと考えてください。ブラウザで MQTT を扱うには、**MQTT.js** というライブラリを使います。

### ダッシュボードの構成

テンプレートの `dashboard/` フォルダーに、ダッシュボードの一式が入っています。

| ファイル | 中身 | この本で |
|---|---|---|
| `index.html` | 画面の骨組み | 書き換えない |
| `style.css` | 見た目 | 書き換えない |
| `app.js` | 画面の表示・ブローカーへの接続・設定の保存 | 書き換えない |
| `iot.js` | トピックとメッセージの扱い | **書く** |

M5Stack 側の `main.cpp` と `iot.cpp` の関係と同じです。画面づくりのような、IoT とは直接関係のない部分は `app.js` が受け持ちます。`iot.js` には、MQTT のトピックとメッセージを扱う、IoT の中心になる部分だけを書きます。

### まず開いてみる

`dashboard/index.html` を、パソコンのブラウザで開いてみましょう。エクスプローラー（Mac では Finder）でテンプレートのフォルダーを開き、`dashboard` の中の `index.html` をダブルクリックすると、多くの場合、ふだん使っているブラウザで開きます。

最初に開いたときは、「接続の設定」が開いた状態になっています。

| 項目 | 入れるもの |
|---|---|
| ブローカーのURL（WebSocket） | はじめから `wss://broker.hivemq.com:8884/mqtt` が入っている。そのままでよい |
| グループ名 | M5Stack の `config.h` の `GROUP_NAME` と同じもの |
| ユーザー名・パスワード | 章「IoTのセキュリティ」から使う。今は空のまま |

「接続する」を押すと、右上が「接続済み（グループ: …）」に変わります。ただし、まだ何も表示されず、画面の上に「iot.js の topicsToSubscribe をまだ書いていません」と出ます。

入れた設定は、そのブラウザの中（localStorage）にだけ保存されます。次に開いたときは、自動で接続します。

:::note[MQTT.js の読み込み方]
`index.html` は、MQTT.js を unpkg という配信サービスから読み込んでいます。

```html title="dashboard/index.html（抜粋）"
<script src="https://unpkg.com/mqtt@5.18.0/dist/mqtt.min.js"
  integrity="sha384-fPaUMi3iVOFDLUr6NLsuH7txZoGCxmmPYGMA00IgHv50R98C91hlsgiFF7MR08iR"
  crossorigin="anonymous"></script>
```

`integrity` は、ファイルの中身から計算した「指紋」です。配信サービスのファイルが、もし誰かに書き換えられていたら、指紋が合わなくなり、ブラウザは読み込みを拒否します。外から読み込むスクリプトには、こうした確認を付けておくと安心です。
:::

---

## 自分の機器の値を表示する

`dashboard/iot.js` を開いてください。M5Stack の `iot.cpp` と同じように、「ここを書く」になっている関数が並んでいます。

### topicsToSubscribe: 購読するトピックを決める

```js title="dashboard/iot.js"
// グループの全員の測定値（env）と状態（status）を受け取るための、
// トピックの一覧（配列）を返す。
// 例: ['m5iot/<グループ名>/+/env', 'm5iot/<グループ名>/+/status']
function topicsToSubscribe(group) {
  // ここを書く
  notWritten('topicsToSubscribe', 'ブラウザで見る');
  return [];
}
```

`app.js` は、ブローカーにつながったときにこの関数を呼び、返ってきたトピックを購読します。

```js title="dashboard/app.js（抜粋）"
  client.on('connect', () => {
    setConnection('connected', `接続済み（グループ: ${group}）`);
    // iot.js の topicsToSubscribe: 受け取るトピック
    const topics = topicsToSubscribe(group);
    if (Array.isArray(topics) && topics.length > 0) {
      client.subscribe(topics, (error) => {
        if (error) console.error('subscribe に失敗しました', error);
      });
    }
  });
```

次のように書きます。

```js title="dashboard/iot.js"
function topicsToSubscribe(group) {
  // + は「この1段は何でもよい」という意味（ワイルドカード）
  return [`m5iot/${group}/+/env`, `m5iot/${group}/+/status`];
}
```

`` ` `` （バッククォート）で囲んだ文字列の中では、`${group}` のところに変数の値が入ります。グループ名が `tanaka-home-4821` なら、`m5iot/tanaka-home-4821/+/env` になります。

前の章で見たワイルドカード `+` を、機器ID のところに使っています。こうすると、グループの中のどの機器から届いた測定値も、1つの購読でまとめて受け取れます。`status`（機器の状態）は、次の章で M5Stack から送るようにします。今のうちに購読だけしておきます。

### parseMessage: 届いたメッセージを読み解く

```js title="dashboard/iot.js"
// 届いたメッセージを読み解いて、次の形のオブジェクトを返す。
//   { deviceId: 'a1b2c3', kind: 'env', data: { temperature: 23.4, ... } }
// トピックの形が違うときや、中身が JSON として読めないときは null を返す。
function parseMessage(topic, text) {
  // ここを書く
  notWritten('parseMessage', 'ブラウザで見る');
  return null;
}
```

メッセージが届くたびに、`app.js` はこの関数を呼びます。`topic` は届いたトピック、`text` は中身の文字列です。ワイルドカードで購読しているので、どの機器から届いたかは、トピックを見ないとわかりません。

```js title="dashboard/iot.js"
function parseMessage(topic, text) {
  // m5iot/<グループ名>/<機器ID>/<種類> を / で区切る
  const parts = topic.split('/');
  if (parts.length !== 4 || parts[0] !== 'm5iot') return null;
  const [, , deviceId, kind] = parts;

  let data;
  try {
    data = JSON.parse(text);
  } catch {
    return null;
  }
  if (data === null || typeof data !== 'object') return null;
  return { deviceId, kind, data };
}
```

前半でトピックを、後半で中身を読み解いています。

**トピックを区切る**

`topic.split('/')` で、トピックを `/` のところで区切って配列にします。`m5iot/tanaka-home-4821/a1b2c3/env` なら、`['m5iot', 'tanaka-home-4821', 'a1b2c3', 'env']` です。4つに分かれなかったり、先頭が `m5iot` でなかったりしたら、この本の形ではないので `null` を返します。

`const [, , deviceId, kind] = parts;` は、配列の3番目を `deviceId` に、4番目を `kind` に取り出す書き方です。先頭の2つは使わないので、`,` だけを書いて飛ばしています。

**中身を読む**

`JSON.parse()` で、JSON の文字列を JavaScript のオブジェクトにします。M5Stack 側の `deserializeJson()` と同じ役割です。

JSON として読めない文字列が届くと、`JSON.parse()` はエラーを投げます。`try { … } catch { … }` で受け止めて、`null` を返すようにしています。`JSON.parse('123')` のように、JSON としては正しくてもオブジェクトではない場合もあるので、最後に `typeof data !== 'object'` でも確かめています。

### 確かめる

`iot.js` を保存して、ブラウザを再読み込みしてください。M5Stack の電源が入っていれば、すぐにカードが1枚表示されます。前の章で retain を付けて送っているので、最後に送った値がすぐ届くのです。

- カードの見出しには、機器ID（`a1b2c3` のような6文字）が出る。名前は、次の章で M5Stack が状態（status）を送るようになると表示される
- M5Stack のボタンC を押すと、温度・湿度・気圧が更新される
- 値が2回以上届くと、温度と湿度の変化がグラフで描かれる

画面の上のお知らせは「iot.js の buildCommand をまだ書いていません」に変わります。カードの「音を鳴らす」と「送る」は、次の章で使えるようにします。

:::tip[うまく表示されないとき]
ブラウザの開発者ツール（多くのブラウザで F12 キー）の「コンソール」を開くと、エラーの内容が出ています。カードが出ないときは、次を確かめてください。

- 接続の設定のグループ名が、M5Stack の `GROUP_NAME` と同じか（大文字・小文字も含めて）
- 前の章で、MQTT の Web クライアントでは値が届いていたか
- `iot.js` を保存したか
:::

### 届いた文字は、文字として表示する

`app.js` には、届いた値を画面に出すところで、決まりを1つ守っています。**届いた文字は、すべて `textContent` で入れる**ことです。

```js title="dashboard/app.js（抜粋）"
  el.querySelector('.device-name').textContent = device.name || device.id;
```

前の章で見たとおり、公開ブローカーには、誰でもデータを送れます。誰かが、あなたのグループのトピックに、名前として `<img src=x onerror="…">` のような HTML を送ってきたとします。これを `innerHTML` で画面に入れると、ブラウザは HTML として読み、`onerror` に書かれたプログラムを実行してしまいます。

`textContent` で入れれば、ブラウザは HTML としてではなく、ただの文字として表示します。外から届いたデータは信用しない。IoT に限らず、Web のプログラムを書くときの基本です。

---

## グループ全員の値を並べる

ワイルドカードで購読しているので、同じグループ名の機器が何台あっても、ダッシュボードは自動でカードを増やします。

M5Stack を2台以上持っているなら、どちらにも同じ `GROUP_NAME` を書いて書き込んでみてください。部屋ごとに置くと、場所による温度や湿度の違いが一目でわかります。`DEVICE_NAME` を `"リビング"`・`"寝室"` のように変えておくと、次の章からはカードの見出しに名前が出ます。

```mermaid
flowchart LR
    M1["M5Stack<br/>a1b2c3"] -- "m5iot/グループ/a1b2c3/env" --> B["ブローカー"]
    M2["M5Stack<br/>d4e5f6"] -- "m5iot/グループ/d4e5f6/env" --> B
    B -- "m5iot/グループ/+/env に<br/>あてはまるものを全部" --> D["ダッシュボード<br/>（カードが2枚）"]
```

:::tip[ワークショップで使うとき]
参加者全員に同じグループ名を伝えると、全員の M5Stack が1つのダッシュボードに並びます。会場の中でも、窓ぎわと入口付近で温度が違ったり、人が集まっている机のまわりだけ湿度が高かったりと、思った以上に差が出ます。

講師のパソコンでこのダッシュボードをプロジェクターに映しておくと、自分の M5Stack の値が届いた瞬間がわかり、盛り上がります。参加者が個人で試すときは、それぞれ別のグループ名にしてもらいます。
:::

---

## GitHub Pagesで公開する

今は、パソコンの中のファイルを開いているので、ほかの端末からは見られません。GitHub Pages を使って、インターネットに公開しましょう。スマートフォンからも、外出先から部屋の様子を見られるようになります。

1. GitHub で、テンプレートから作った自分のリポジトリを開く
2. **Settings** → **Pages** を開く
3. Source を **Deploy from a branch** にする
4. Branch を `main`、フォルダーを `/ (root)` にして、**Save** を押す

数分待つと、次の URL でダッシュボードが開けるようになります。

```text
https://<GitHubのユーザー名>.github.io/<リポジトリ名>/dashboard/
```

最後の `/dashboard/` を忘れないでください。リポジトリのいちばん上ではなく、`dashboard` フォルダーの中にあるからです。

公開されるのは、変更をコミットして GitHub にプッシュしたものです。`iot.js` を書いたら、コミットとプッシュをしてから開いてください。

### 公開して大丈夫か

リポジトリを公開すると、ダッシュボードのプログラムも誰でも見られるようになります。それでも困らないのは、次の理由からです。

- Wi-Fi のパスワードが入った `secrets.h` は、Git の管理から外してある
- ダッシュボードのグループ名やパスワードは、プログラムには書かず、開いた人のブラウザの中にだけ保存する

公開したダッシュボードを誰かが開いても、その人が自分でグループ名などを入れない限り、何も表示されません。ただし、公開ブローカーを使っている間は、グループ名を知っている人なら誰でも値を見られる、という点は変わりません。

:::note
GitHub Pages は、公開リポジトリなら無料で使えます。非公開のリポジトリで使うには、有料のプランが必要です（2026年12月時点）。
:::

スマートフォンで開いたら、もう一度「接続の設定」にグループ名を入れて接続します。設定はブラウザごとに保存されるので、パソコンとスマートフォンで、それぞれ一度ずつ入れる必要があります。

---

## この章のまとめ

- ブラウザからは、WebSocket の上の MQTT でブローカーにつなぐ。中は同じブローカーなので、M5Stack のデータが届く
- ワイルドカード `+` で購読すれば、グループの全機器のデータを1つの購読で受け取れ、トピックを区切ればどの機器から届いたかがわかる
- 外から届いた文字は `textContent` で表示し、HTML として扱わない
- GitHub Pages で公開すると、スマートフォンや外出先からも見られる

次の章では、反対向きの通信を作ります。ダッシュボードのボタンから、M5Stack の音を鳴らしたり、画面にメッセージを出したりします。
