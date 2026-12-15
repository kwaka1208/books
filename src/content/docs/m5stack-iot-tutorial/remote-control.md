---
title: "ブラウザから操作する"
description: "ブラウザのボタンからM5Stackに命令を送り、音を鳴らしたり表示を切り替えたりします。機器側でのsubscribe、命令の形の決め方、機器がつながっているかを知らせるLWTを説明します。"
sidebar:
  order: 13
---

ここまでのデータは、M5Stack からブラウザへの一方通行でした。この章では向きを逆にして、**ブラウザから M5Stack を動かします**。ダッシュボードの「音を鳴らす」を押すと M5Stack が鳴り、メッセージを送ると M5Stack の画面に出る、というところまで作ります。

最後に、M5Stack がつながっているかどうかをダッシュボードに出す仕組み（LWT）も加えます。

この章では、ダッシュボードと M5Stack の両方を書きます。

| ファイル | 関数 | すること |
|---|---|---|
| `dashboard/iot.js` | `buildCommand` | 送る命令を作る |
| `src/iot.cpp` | `handleCommand` | 届いた命令に従って動く |
| `src/iot.cpp` | `beginMqtt`・`keepMqtt` | 命令を受け取れるようにする（前の章で書いたものに書き足す） |

---

## 命令の形を決める

### 命令用のトピック

MQTT では、送る側も受け取る側も、ブローカーにつないでいるだけです。M5Stack がブラウザから命令を受け取るには、M5Stack が**命令用のトピックを購読**しておけばよいのです。向きが逆になるだけで、仕組みは前の章までと同じです。

```mermaid
flowchart LR
    D["ダッシュボード"] -- "publish<br/>m5iot/グループ/a1b2c3/cmd" --> B["ブローカー"]
    B -- "届ける" --> M["M5Stack<br/>a1b2c3"]
    M -. "subscribe<br/>m5iot/グループ/a1b2c3/cmd" .-> B
```

トピックは、章「MQTTでデータを送る」で決めた形の、種類のところを `cmd` にしたものです。

```text
m5iot/<グループ名>/<機器ID>/cmd
```

機器ID が入っているので、命令は、その機器だけに届きます。グループの中の、リビングの M5Stack だけを鳴らせます。

### 中身は JSON にする

命令の中身は、測定値と同じく JSON にします。

| 命令 | 中身 |
|---|---|
| 音を鳴らす | `{"action": "beep"}` |
| 画面にメッセージを出す | `{"action": "message", "text": "ごはんできたよ"}` |

`beep` だけなら、中身をただの文字列 `beep` にする方法もあります。それでも JSON にしておくのは、あとから命令を増やしやすいからです。`action` で命令の種類を決め、命令ごとに必要な値（`text` など）を足していけます。

---

## 命令を送る（ダッシュボード）

### buildCommand の約束

```js title="dashboard/iot.js"
// 機器に送る命令を作る。送り先のトピックと、中身（JSON の文字列）を返す。
//   action が 'beep' のとき    … { "action": "beep" }
//   action が 'message' のとき … { "action": "message", "text": "..." }
// 返す形: { topic: 'm5iot/<グループ名>/<機器ID>/cmd', payload: '{"action":"beep"}' }
function buildCommand(group, deviceId, action, text) {
  // ここを書く
  notWritten('buildCommand', 'ブラウザから操作する');
  return null;
}
```

カードの「音を鳴らす」や「送る」を押すと、`app.js` がこの関数を呼び、返ってきたトピックと中身で publish します。

### 書いてみる

```js title="dashboard/iot.js"
function buildCommand(group, deviceId, action, text) {
  const command = { action };
  if (action === 'message') command.text = text;
  return {
    topic: `m5iot/${group}/${deviceId}/cmd`,
    payload: JSON.stringify(command),
  };
}
```

`{ action }` は、`{ action: action }` を短く書いたものです。`JSON.stringify()` は、前の章の `JSON.parse()` の反対で、オブジェクトを JSON の文字列にします。

### 送れているか確かめる

ダッシュボードを再読み込みすると、画面の上のお知らせが消えます。

M5Stack 側はまだ受け取る準備ができていないので、本当に送れているかは、章「MQTTでデータを送る」で使った HiveMQ の Web クライアントで確かめます。Web クライアントで `m5iot/<グループ名>/#` を購読したまま、ダッシュボードの「音を鳴らす」を押してください。

```text
m5iot/tanaka-home-4821/a1b2c3/cmd  {"action":"beep"}
```

このようなメッセージが Web クライアントに届いていれば、ダッシュボード側はできあがりです。

---

## 命令を受け取る（M5Stack）

次は受け取る側です。M5Stack では、3か所を書き足します。

1. ブローカーにつないだら、命令用のトピックを購読する（`keepMqtt`）
2. メッセージが届いたら呼ばれる関数を登録する（`beginMqtt`）
3. 届いた命令に従って動く（`handleCommand`）

### 1. 命令用のトピックを購読する

前の章で書いた `keepMqtt` の、つながったあとのところに、1行足します。

```cpp title="src/iot.cpp" ins={6-7}
  if (!mqtt.connect(clientId.c_str(), user, password)) {
    Serial.printf("MQTTブローカーにつながりませんでした（%d）\n", mqtt.state());
    return false;
  }

  // 自分あての命令を受け取る
  mqtt.subscribe(topicFor("cmd").c_str());
  return true;
}
```

`setup()` で1回だけ購読するのではなく、**つながるたびに**購読しているところがポイントです。PubSubClient の初期の設定では、ブローカーとのつながりが一度切れると、購読していたトピックもブローカー側で忘れられてしまいます。つなぎ直したら、購読もやり直す必要があるのです。

### 2. 届いたら呼ばれる関数を登録する

`beginMqtt` の上に、`onMessage` という関数を新しく書き、`beginMqtt` に1行足します。

```cpp title="src/iot.cpp" ins={1-9,14}
// ブローカーからメッセージが届いたときに呼ばれる。中身を文字列にして handleCommand に渡す
static void onMessage(char* topic, byte* payload, unsigned int length) {
  String text;
  text.reserve(length);
  for (unsigned int i = 0; i < length; i++) text += (char)payload[i];
  Serial.printf("命令が届きました: %s\n", text.c_str());
  handleCommand(text.c_str());
}

void beginMqtt() {
  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  mqtt.setBufferSize(512);
  mqtt.setCallback(onMessage);  // メッセージが届いたら onMessage を呼ぶ
}
```

`setCallback()` に関数を渡しておくと、メッセージが届いたときに、PubSubClient がその関数を呼んでくれます。「何かが起きたら呼んでもらう」関数を、**コールバック**と言います。JavaScript の `addEventListener` で、クリックされたら呼ばれる関数を登録するのと同じ考え方です。

実際に呼ばれるのは、`keepMqtt` の中の `mqtt.loop()` を実行しているときです。`loop()` を止めずに回しているので、命令は届いてすぐに処理されます。

PubSubClient は、届いた中身を「バイトの並び」（`payload`）と「長さ」（`length`）で渡してきます。末尾に文字列の終わりの印が付いていないので、そのままでは文字列として扱えません。`onMessage` では、1バイトずつ `String` に足して、文字列にしてから `handleCommand` に渡しています。

関数の前の `static` は、この関数を `iot.cpp` の中だけで使う、という印です。

### 3. 届いた命令に従って動く

```cpp title="src/iot.cpp"
// ブラウザから届いた命令（JSON）に従って動く。
//   {"action": "beep"}                     … 音を鳴らす
//   {"action": "message", "text": "..."}   … 画面にメッセージを出す（20文字くらいまで表示できる）
// 知らない命令は、何もしない。
void handleCommand(const char* payload) {
  JsonDocument doc;
  if (deserializeJson(doc, payload)) {
    Serial.println("命令を読めませんでした");
    return;
  }
  const char* action = doc["action"] | "";
  if (strcmp(action, "beep") == 0) {
    beep();
  } else if (strcmp(action, "message") == 0) {
    showMessage(doc["text"] | "");
  } else {
    Serial.printf("知らない命令です: %s\n", action);
  }
}
```

章「Web APIから情報を取る」と同じ方法で JSON を読み、`action` の値によって動きを変えています。

- `beep` なら、章「画面とボタン」で書いた `beep()` を呼ぶ
- `message` なら、`main.cpp` の `showMessage()` で、お知らせ欄に10秒間メッセージを出す
- それ以外は、何もしない

`strcmp()` は、2つの文字列を比べる関数で、同じなら `0` を返します。C++ の `const char*` の文字列は、`==` では中身を比べられないため、この関数を使います。

`doc["action"] | ""` の `| ""` は、`action` がなかったときに空の文字列を使う、という意味です。前の章と同じ書き方です。

### 知らない命令は無視する

最後の `else` で、知らない命令を**何もせずに無視している**のは、大事な決まりです。

今は公開ブローカーを使っているので、トピックさえわかれば、誰でもあなたの M5Stack に命令を送れます。JSON として読めない文字や、知らない `action` が届くこともありえます。そのたびに止まったり、思わぬ動きをしたりしないよう、**決めた命令だけに反応し、それ以外は無視する**ように作ります。

同じ理由で、公開ブローカーにつないでいる間は、「玄関の鍵を開ける」のような、知らない人に実行されたら困る命令は作らないでください。章「IoTのセキュリティ」で、自分しか命令を送れないブローカーに切り替えます。

### 確かめる

書き込んで、ダッシュボードから試しましょう。

- 「音を鳴らす」を押すと、M5Stack が「ピッ」と鳴る
- メッセージを入れて「送る」を押すと、M5Stack のお知らせ欄に青い帯でメッセージが10秒間出る
- シリアルモニターに「命令が届きました: {"action":"beep"}」のように出る

スマートフォンで GitHub Pages のダッシュボードを開いていれば、家の外から部屋の M5Stack を鳴らすこともできます。

---

## つながっているかを知らせる（LWT）

### 突然いなくなった機器に気づく

ダッシュボードには、最後に届いた値が表示され続けます。M5Stack の電源が切れても、ダッシュボードを見ているだけでは、それに気づけません。値が更新されていないのは、部屋の温度が変わっていないからなのか、M5Stack が止まっているからなのか、区別がつかないのです。

自分で「切れます」と送れればよいのですが、電源が急に切れたり、Wi-Fi が急に届かなくなったりしたときは無理です。送る暇がありません。

そこで使うのが **LWT**（Last Will and Testament、遺言）です。M5Stack は、ブローカーにつなぐときに「もし私が突然いなくなったら、このトピックに、このメッセージを送ってください」と、**遺言を預けておきます**。ブローカーは、M5Stack とのつながりが途切れたことに気づくと、預かっていたメッセージを代わりに送ってくれます。

```mermaid
sequenceDiagram
    participant M as M5Stack
    participant B as ブローカー
    participant D as ダッシュボード
    M->>B: つなぐ（遺言: status に offline）
    M->>B: status に online を送る
    B->>D: online
    Note over M: 電源が切れる
    Note over B: しばらく合図が来ない…
    B->>D: 預かっていた offline を送る
```

ブローカーが「途切れた」と気づくのは、章「MQTTでデータを送る」で見た、`mqtt.loop()` の「まだいますよ」という合図が来なくなったときです。PubSubClient は15秒ごとに合図を送る設定なので、多くのブローカーでは、合図が来なくなってから20秒ほどで遺言を送ります。

### keepMqtt を書き換える

`keepMqtt` の、`mqtt.connect()` から後ろを、次のように書き換えます。

```cpp title="src/iot.cpp"
bool keepMqtt() {
  if (mqtt.connected()) {
    mqtt.loop();
    return true;
  }

  static uint32_t lastTry = 0;
  static bool tried = false;
  if (tried && millis() - lastTry < 5000) return false;
  tried = true;
  lastTry = millis();

  String clientId = String("m5iot-") + deviceId();
  const char* user = strlen(MQTT_USER) > 0 ? MQTT_USER : nullptr;
  const char* password = strlen(MQTT_PASSWORD) > 0 ? MQTT_PASSWORD : nullptr;

  // LWT: この機器が突然切れたら、ブローカーが代わりに「offline」を送ってくれる
  String statusTopic = topicFor("status");
  JsonDocument will;
  will["state"] = "offline";
  will["name"] = DEVICE_NAME;
  char willText[128];
  serializeJson(will, willText);

  if (!mqtt.connect(clientId.c_str(), user, password, statusTopic.c_str(), 1, true, willText)) {
    Serial.printf("MQTTブローカーにつながりませんでした（%d）\n", mqtt.state());
    return false;
  }

  // つながったことを知らせる（retain で残しておく）
  JsonDocument status;
  status["state"] = "online";
  status["name"] = DEVICE_NAME;
  char statusText[128];
  size_t length = serializeJson(status, statusText);
  mqtt.publish(statusTopic.c_str(), (const uint8_t*)statusText, length, true);

  // 自分あての命令を受け取る
  mqtt.subscribe(topicFor("cmd").c_str());
  return true;
}
```

増えたのは、遺言を預けるところと、つながったことを知らせるところです。

**遺言を預ける**

`mqtt.connect()` に、引数が4つ増えています。

| 引数 | 値 | 意味 |
|---|---|---|
| 遺言のトピック | `statusTopic` | `m5iot/<グループ名>/<機器ID>/status` |
| 遺言の QoS | `1` | 少なくとも1回は届ける |
| 遺言の retain | `true` | ブローカーに残しておく |
| 遺言の中身 | `willText` | `{"state":"offline","name":"わたしの部屋"}` |

遺言は QoS 1 にしています。測定値は30秒後にまた届きますが、「いなくなった」という知らせは一度しか送られないので、確実に届けたいからです。

**つながったことを知らせる**

つながったら、同じ `status` のトピックに、自分で `online` を送ります。retain を付けているので、ブローカーに残っていた `offline` が `online` で上書きされます。

ダッシュボードは、前の章から `status` のトピックも購読しています。`status` に含まれる `name` は、カードの見出しに使われます。この章から、見出しが機器ID ではなく `DEVICE_NAME` の名前に変わります。

### 確かめる

書き込んで、ダッシュボードを見てください。

- カードの見出しが `DEVICE_NAME` の名前（初期値は「わたしの部屋」）になり、横に「オンライン」と出る
- M5Stack の電源を切る（USB ケーブルを抜き、電池が入っている機種は電源ボタンで切る）
- 20〜30秒ほどすると、「オフライン」に変わり、カードが薄く表示される
- 電源を入れ直すと、「オンライン」に戻る

電源を切ってすぐには変わらないのは、ブローカーが「合図が来ない」と判断するまでに時間がかかるからです。

お知らせ欄の「judgeAlert をまだ書いていません」は、そのままです。次の章で書きます。

---

## 深掘り: 命令が届かなかったら

ダッシュボードから命令を送ったとき、M5Stack がブローカーにつながっていなかったら、その命令はどうなるでしょうか。

ダッシュボードは QoS 0 で、retain を付けずに送っています。購読している相手がいなければ、ブローカーは命令をすぐに捨てます。M5Stack があとからつないでも、届きません。

「音を鳴らす」なら、それで困りません。30分前に押した「音を鳴らす」が、M5Stack の電源を入れた瞬間に鳴ったら、かえって驚きます。命令に retain を付けてはいけないのも、同じ理由です。付けてしまうと、M5Stack はつなぎ直すたびに、最後の命令をもう一度受け取って実行してしまいます。

反対に、「エアコンの設定温度を26℃にする」のような**状態を表す命令**なら、遅れてでも届いてほしいかもしれません。命令ごとに「遅れて届いたらどうなるか」を考えて、QoS と retain を選びます。

---

## この章のまとめ

- 機器が命令用のトピック（`…/cmd`）を購読すれば、ブラウザから機器に命令を送れる
- 購読はつながるたびにやり直す。メッセージはコールバックで受け取り、`mqtt.loop()` の中で処理される
- 命令は JSON の `action` で種類を決め、知らない命令は何もせずに無視する
- LWT で「いなくなったら offline」を預けておくと、機器が突然止まってもダッシュボードで気づける

次の章では、部屋が乾燥しすぎたり、暑くなりすぎたりしたときに、M5Stack とダッシュボードで知らせるようにします。
