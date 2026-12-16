---
title: "3-3 MQTTでデータを送る"
description: "IoTでよく使われる通信方式MQTTで、測定値をインターネットに送ります。ブローカーを介したpublish/subscribeのしくみ、トピックの設計、QoSとretainを説明します。"
sidebar:
  order: 303
---

前の節では、M5Stack からインターネットに「ください」と頼んで、天気を受け取りました。この節では反対に、M5Stack が測った値を、インターネットの向こうに**送り出します**。

使うのは **MQTT** という仕組みです。IoT 機器のデータのやりとりで、とてもよく使われています。この節で書く関数は4つです。

| 関数 | すること |
|---|---|
| `topicFor` | 送り先の名前（トピック）を作る |
| `beginMqtt` | ブローカーの場所を設定する |
| `keepMqtt` | ブローカーにつながっているかを確かめ、切れていたらつなぎ直す |
| `publishReading` | 測った値を JSON にまとめて送る |

---

## MQTTのしくみ

### ブローカー・publish・subscribe

MQTT では、データを送る側と受け取る側が、直接やりとりしません。間に **ブローカー** というサーバーが入って、データを配ります。

```mermaid
flowchart LR
    M1["M5Stack<br/>（リビング）"] -- "publish（送る）" --> B["ブローカー"]
    M2["M5Stack<br/>（寝室）"] -- "publish（送る）" --> B
    B -- "届ける" --> D1["ブラウザ<br/>（ダッシュボード）"]
    B -- "届ける" --> D2["スマートフォン"]
    D1 -. "subscribe（購読）" .-> B
    D2 -. "subscribe（購読）" .-> B
```

- 送る側は、**トピック**という宛名を付けて、ブローカーにデータを渡します。これを **publish**（発行）と言います
- 受け取る側は、「このトピックのデータがほしい」とブローカーに伝えておきます。これを **subscribe**（購読）と言います
- ブローカーは、データが届いたら、そのトピックを購読している全員に配ります

雑誌の出版社と定期購読の関係に似ています。M5Stack は、誰が読んでいるかを知らなくてもかまいません。読む人が0人でも10人でも、M5Stack がすることは、ブローカーに1回送ることだけです。

### HTTPとの違い

前の節の HTTP と比べると、MQTT の特徴が見えてきます。

| | HTTP（前の節） | MQTT |
|---|---|---|
| 形 | 頼むと返事が来る（1対1） | ブローカーが配る（1対多） |
| つなぎ方 | やりとりのたびにつなぐ | つなぎっぱなしにする |
| データの向き | 頼んだ側に返ってくる | どちら向きにも、いつでも送れる |
| 1回のやりとりの重さ | 毎回、URL や付帯情報を送る | 最小で数バイトの付帯情報だけ |

つなぎっぱなしにしているので、ブローカーから M5Stack に向けて、いつでもデータを届けられます。この性質は、4-2で、ブラウザから M5Stack に命令を送るときに使います。

### この本で使うブローカー

ブローカーは自分で用意することもできますが、はじめは、誰でも使える**公開ブローカー**を使います。この本では、HiveMQ 社が公開している `broker.hivemq.com` を使います。テンプレートの `secrets.example.h` にも、はじめからこれが書いてあります。

```cpp title="include/secrets.h（抜粋）"
#define MQTT_HOST "broker.hivemq.com"
#define MQTT_PORT 1883
#define MQTT_USER ""
#define MQTT_PASSWORD ""
```

:::caution[公開ブローカーに送ったデータは、誰でも見られる]
公開ブローカーには、ユーザー名もパスワードもいりません。手軽な反面、**トピックの名前さえわかれば、世界中の誰でも、あなたの M5Stack が送ったデータを読めます**。誰かが、あなたの M5Stack あてに命令を送ることもできます。

部屋の温度や湿度は、知られても大きな問題にはなりにくい情報です。それでも、名前や住所のような個人の情報は、`DEVICE_NAME` や `GROUP_NAME` に入れないでください。5-3で、パスワードと暗号化を使った、自分専用のブローカーに切り替えます。
:::

---

## トピックを設計する

### トピックの形

トピックは、`/` で区切った文字列です。ファイルのパスのように、大きなまとまりから小さなまとまりへと並べます。この本では、次の形に決めています。

```text
m5iot/<グループ名>/<機器ID>/<種類>
```

| 部分 | 例 | 意味 |
|---|---|---|
| `m5iot` | `m5iot` | この本のトピックだという印 |
| グループ名 | `tanaka-home` | 自分の機器のまとまり。`config.h` の `GROUP_NAME` |
| 機器ID | `a1b2c3` | 1台ずつ違う ID |
| 種類 | `env` | 何のデータか。`env`（測定値）・`status`（状態）・`cmd`（命令） |

たとえば、グループ `tanaka-home` の機器 `a1b2c3` の測定値は、`m5iot/tanaka-home/a1b2c3/env` に送ります。

この形にしておくと、受け取る側は、**ワイルドカード**を使ってまとめて購読できます。`+` は1つの部分、`#` はそこから下すべてにあてはまります。

| 購読するトピック | 受け取れるもの |
|---|---|
| `m5iot/tanaka-home/a1b2c3/env` | 機器 `a1b2c3` の測定値だけ |
| `m5iot/tanaka-home/+/env` | グループ内の全機器の測定値 |
| `m5iot/tanaka-home/#` | グループ内の全機器の、すべての種類のデータ |

次の章で作るダッシュボードは、2つ目の形で、グループ内の全機器の測定値を受け取っています。

### 機器IDはぶつからない

この本のテンプレートは、たくさんの人が同じものを使います。ワークショップでは、同じ会場の30台がまったく同じプログラムで動くこともあります。それでも、機器ID は1台ずつ違います。

機器ID は、`main.cpp` の `deviceId()` が、ESP32 の **MAC アドレス**から作っています。MAC アドレスは、ネットワークにつながる部品の1つずつに割り当てられた番号で、工場で書き込まれています。その末尾の6文字を使っているので、プログラムが同じでも、機器ごとに違う ID になります。自分の機器ID は、ボタンA で開く2ページ目の「機器ID」で確かめられます。

### グループ名を決める

`include/config.h` の `GROUP_NAME` を、自分のグループ名に変えましょう。

```cpp title="include/config.h"
#define GROUP_NAME "change-me"
```

- 英小文字・数字・ハイフン（`-`）だけを使う
- ほかの人と重ならない名前にする。公開ブローカーは世界中の人が使っているので、`test` や `home` のような短い名前は避ける
- 個人を特定できる情報（フルネーム、住所、電話番号など）は入れない

たとえば `tanaka-home` のように、呼び名と場所を組み合わせ、さらに数字を足して `tanaka-home-4821` のようにしておくと、まず重なりません。ワークショップでは、講師から伝えられた名前を使ってください。

グループ名が `change-me` のままだと、2ページ目に「config.h のグループ名を決めましょう」と出ます。

---

## 測定値を送る

### topicFor: トピックを作る

```cpp title="src/iot.cpp"
// この機器のトピックを作る。kind は "env"（測定値）"status"（状態）"cmd"（命令）のどれか。
// 例: m5iot/<グループ名>/<機器ID>/env
String topicFor(const char* kind) {
  return String("m5iot/") + GROUP_NAME + "/" + deviceId() + "/" + kind;
}
```

`String` は、Arduino で文字列を扱う型です。`+` で文字列をつなげられます。最初の `"m5iot/"` だけを `String(…)` で囲んでいるのは、`" "` で書いた文字列どうしは、C++ ではそのまま `+` でつなげられないからです。先頭を `String` にしておけば、あとは順につながっていきます。

### beginMqtt: ブローカーの場所を設定する

```cpp title="src/iot.cpp"
// MQTTブローカーの場所を設定する。
void beginMqtt() {
  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  mqtt.setBufferSize(512);
}
```

`mqtt` は、`iot.cpp` の最初のほうで用意している、MQTT でやりとりする道具です。**PubSubClient** というライブラリを使っています。

```cpp title="src/iot.cpp（抜粋）"
static WiFiClient net;           // インターネットとやりとりする通信路
static PubSubClient mqtt(net);   // MQTTでやりとりする道具
```

`setServer()` でブローカーの場所を、`setBufferSize()` で一度に送受信できる大きさ（バイト数）を決めます。PubSubClient の最初の大きさは256バイトで、トピックと JSON を合わせると足りなくなることがあるため、512バイトに広げています。

`main.cpp` は、Wi-Fi に初めてつながったときに、1回だけ `beginMqtt()` を呼びます。

### keepMqtt: つながりを保つ

```cpp title="src/iot.cpp"
// ブローカーにつながっていれば、届いたメッセージを処理して true を返す。
// 切れていたら、5秒ごとにつなぎ直しを試みる。つながったら true、だめなら false を返す。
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
  // ユーザー名がない（公開ブローカー）ときは nullptr を渡す
  const char* user = strlen(MQTT_USER) > 0 ? MQTT_USER : nullptr;
  const char* password = strlen(MQTT_PASSWORD) > 0 ? MQTT_PASSWORD : nullptr;

  if (!mqtt.connect(clientId.c_str(), user, password)) {
    Serial.printf("MQTTブローカーにつながりませんでした（%d）\n", mqtt.state());
    return false;
  }
  return true;
}
```

3-1の `keepWiFi` と同じ形です。つながっていれば `true`、切れていたら間隔をあけてつなぎ直します。違うところを3つ見ておきましょう。

**`mqtt.loop()` を毎回呼ぶ**

つながっているときに呼んでいる `mqtt.loop()` は、ブローカーとのつながりを保つための関数です。しばらくやりとりがないと、PubSubClient はブローカーに「まだいますよ」という短い合図を送ります。ブローカーから届いたデータを受け取るのも、この関数です。`loop()` を止めずに回しているからこそ、こまめに呼べます。

**クライアントID**

`mqtt.connect()` の最初の引数は、ブローカーに名乗る名前（クライアントID）です。同じクライアントID で2台がつなぐと、ブローカーは先につないでいたほうを切ってしまいます。ここでも機器ID を使って、`m5iot-a1b2c3` のように1台ずつ違う名前にしています。

**最初の1回は待たない**

一度でもつなごうとしたかを、変数 `tried` で覚えておきます。最初の1回は、5秒待たずにすぐつなぎます。

`mqtt.connect()` は、ブローカーからの返事を待つ関数です。ブローカーにたどり着けないときは、最大で十数秒ほど `loop()` が止まることがあります。

### publishReading: 測った値を送る

```cpp title="src/iot.cpp"
// 測定値と知らせの種類を JSON にまとめて、topicFor("env") に送る。
// 最後の値がブローカーに残るよう、retain を付ける。送れたら true を返す。
bool publishReading(const Reading& reading, Alert alert) {
  JsonDocument doc;
  doc["temperature"] = serialized(String(reading.temperature, 1));
  doc["humidity"] = serialized(String(reading.humidity, 1));
  doc["pressure"] = serialized(String(reading.pressure, 1));
  doc["alert"] = alertName(alert);
  time_t now = time(nullptr);
  if (now > 1700000000) doc["time"] = (long)now;  // 時刻がわかっていれば付ける

  char text[256];
  size_t length = serializeJson(doc, text);
  return mqtt.publish(topicFor("env").c_str(), (const uint8_t*)text, length, true);
}
```

前の節では、ArduinoJson で JSON を**読み取り**ました。今度は反対に、値を入れて JSON の文字列を**作ります**。`doc["名前"] = 値;` で値を入れ、`serializeJson()` で文字列にします。できあがる JSON は、次のような形です。

```json
{"temperature":23.4,"humidity":45.2,"pressure":1013.2,"alert":"none","time":1797345600}
```

| 名前 | 中身 |
|---|---|
| `temperature`・`humidity`・`pressure` | 温度（℃）・湿度（%）・気圧（hPa） |
| `alert` | 知らせの種類。5-1で使う。今は `"none"` |
| `time` | 測った時刻。1970年1月1日からの秒数（UNIX 時間） |

`serialized(String(値, 1))` は、小数点以下1桁にそろえて入れるための書き方です。そのまま `reading.temperature` を入れると、`23.399999` のような長い数になることがあります。コンピューターの小数は、内部では2進数で持っているため、`23.4` をぴったり表せないことがあるからです。センサーの精度を考えると、小数点以下1桁で十分です。

`time` に入れるのは、3-1で合わせた時刻です。時刻がまだ合っていないときは、間違った時刻を送らないよう、`time` を付けずに送ります。

最後の `mqtt.publish()` の引数は、トピック・データ・データの長さ・**retain** です。

### retain: 最後の値を残しておく

ふつうの MQTT のデータは、ブローカーが購読者に配ったら、それで終わりです。購読を始める前に送られたデータは、受け取れません。

測定値は30秒ごとに送っているので、ダッシュボードを開いてから最大30秒、何も表示されない時間ができてしまいます。

**retain**（保持）を `true` にして送ると、ブローカーはそのトピックの**最後のデータを1つ覚えておきます**。新しく購読を始めた人には、覚えておいたデータを、すぐに渡してくれます。ダッシュボードを開いた瞬間に、最新の値が並ぶのはこのおかげです。

### QoS: 届け方の約束

MQTT には、**QoS**（Quality of Service）という、データの届け方の約束が3段階あります。

| QoS | 約束 | 向いているもの |
|---|---|---|
| 0 | 送りっぱなし。届かないこともある | 定期的に送る測定値 |
| 1 | 少なくとも1回は届ける（2回届くこともある） | 取りこぼしたくない知らせ |
| 2 | ちょうど1回だけ届ける | 1回だけ実行したい処理（課金など） |

QoS の数字が大きいほど確実ですが、確認のやりとりが増えて重くなります。PubSubClient の `publish()` は、QoS 0 で送ります。測定値は30秒後にまた送るので、1回くらい届かなくても困りません。

---

## 届いているか確かめる

### 書き込んで、送られているか見る

ブローカーにつながっている間、`main.cpp` は30秒ごと（`config.h` の `PUBLISH_INTERVAL_MS`）に `publishReading()` を呼びます。ボタンC（送信）を押すと、30秒を待たずにすぐ送ります。

書き込むと、画面の上の「MQTT」が黄緑になり、シリアルモニターに次のように出ます。

```text title="シリアルモニター"
MQTTブローカーにつながりました
送信しました（23.4℃ 45.2% 1013.2hPa）
```

ボタンA で2ページ目を開くと、「送信」の行に、最後に送ってから何秒たったかが出ます。

お知らせ欄は「judgeAlert をまだ書いていません」に変わります。これは5-1で書く関数です。次の第4章では、M5Stack ではなくブラウザ側のプログラムを書いていきます。

### パソコンで受け取ってみる

本当にブローカーに届いているか、パソコンで受け取って確かめましょう。MQTT のデータを受け取れる道具（MQTT クライアント）はいろいろありますが、ここでは、インストールのいらない HiveMQ の Web クライアントを使います。

1. ブラウザで [HiveMQ の MQTT Web クライアント](https://www.hivemq.com/demos/websocket-client/) を開く
2. Host が `broker.hivemq.com` になっているのを確かめて、「Connect」を押す
3. 「Add New Topic Subscription」を押し、Topic に `m5iot/<グループ名>/#` と入れて「Subscribe」を押す（`<グループ名>` は自分の `GROUP_NAME`）

画面の構成は変わることがありますが、多くの場合、すぐに `…/env` のデータが表示されます。retain を付けて送っているので、M5Stack が最後に送った値が、30秒を待たずに届きます。

M5Stack のボタンC を押すと、新しい値がすぐに届くはずです。センサーに息を吹きかけてからボタンC を押すと、湿度が上がった値が届きます。

:::note[コマンドで受け取る]
Mosquitto というブローカーのソフトを入れている場合は、付属の `mosquitto_sub` コマンドでも受け取れます。`-v` を付けると、トピックも一緒に表示されます。

```bash
mosquitto_sub -h broker.hivemq.com -t "m5iot/tanaka-home-4821/#" -v
```
:::

### つながらないとき

「MQTTブローカーにつながりませんでした」のかっこの中の番号で、原因の見当がつきます。

| 番号 | 意味 | 確かめること |
|---|---|---|
| `-2` | ブローカーにたどり着けない | `MQTT_HOST`・`MQTT_PORT` の綴り。会社や学校のネットワークでは、1883番ポートが閉じられていることがある |
| `-4` | 返事が来ない | ネットワークが混んでいないか。しばらく待つ |
| `4`・`5` | ユーザー名・パスワードが違う、または許可されていない | 5-3以降の設定 |

1883番ポートが使えないネットワークでは、スマートフォンのテザリングで試すと、原因がネットワーク側にあるかどうかを切り分けられます。

---

## この節のまとめ

- MQTT では、送る側が publish したデータを、ブローカーが購読（subscribe）している全員に配る
- トピックは `m5iot/<グループ名>/<機器ID>/<種類>` の形にし、機器ID は MAC アドレスから作ってぶつからないようにする
- retain を付けて送ると、ブローカーが最後の値を覚えておき、あとから購読した人にもすぐ渡せる
- 公開ブローカーのデータは誰でも読めるので、個人の情報は送らない

次の章では、ブローカーに届いたデータを、ブラウザの画面にまとめて表示するダッシュボードを作ります。
