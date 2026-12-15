---
title: "Web APIから情報を取る"
description: "HTTPでWeb APIを呼び出し、外の天気（気温・湿度）を取得してM5Stackに表示します。JSONの読み方と、ArduinoJsonライブラリでの取り出し方、通信に失敗したときの扱いを説明します。"
sidebar:
  order: 10
---

Wi-Fi につながったので、インターネットから情報をもらってみます。題材は外の天気です。部屋の温度・湿度と外の気温・湿度を並べると、「外は乾いているから、窓を開けても湿度は下がりそう」のような判断ができるようになります。

この章で書くのは `fetchWeather` という関数1つです。

---

## Web APIとHTTP

### URLを送ると、データが返ってくる

ブラウザで Web ページを見るとき、ブラウザはサーバーに URL を送り、サーバーは HTML を返します。このやりとりの決まりが **HTTP** です。

**Web API** も同じ仕組みで動きます。違うのは、返ってくるのが人が読むための HTML ではなく、**プログラムが読むためのデータ**だという点です。M5Stack のプログラムから URL を送れば、天気のデータが返ってきます。

```mermaid
sequenceDiagram
    participant M as M5Stack
    participant A as 天気の Web API
    M->>A: この緯度・経度の、今の天気をください（URL）
    A-->>M: 気温 5.5℃、湿度 65%、天気コード 2（JSON）
```

### 使う API: Open-Meteo

この本では、[Open-Meteo](https://open-meteo.com/) という天気の API を使います。登録や API キーがいらず、URL を送るだけで使えるので、最初に試す API に向いています。個人や教育など、商用でない使い方であれば、無料で使えます（2026年12月時点）。

まずは、ブラウザで試してみましょう。次の URL をブラウザのアドレス欄に貼り付けて開いてください。

```text
http://api.open-meteo.com/v1/forecast?latitude=35.6812&longitude=139.7671&current=temperature_2m,relative_humidity_2m,weather_code
```

URL の `?` から後ろは、API に渡す条件です。`&` で区切って、いくつも渡せます。

| 条件 | 意味 |
|---|---|
| `latitude=35.6812` | 緯度（ここでは東京駅） |
| `longitude=139.7671` | 経度 |
| `current=temperature_2m,relative_humidity_2m,weather_code` | 今の値として、気温・湿度・天気コードがほしい |

`temperature_2m` は「地上2メートルの気温」という意味です。天気予報で発表される気温は、ふつうこの高さで測ったものです。

---

## JSONを読む

### 返ってくるデータの形

ブラウザには、次のような文字が表示されたはずです（値は、そのときの天気によって変わります）。読みやすいように、改行と字下げを入れています。

```json
{
  "latitude": 35.7,
  "longitude": 139.75,
  "current_units": {
    "time": "iso8601",
    "temperature_2m": "°C",
    "relative_humidity_2m": "%",
    "weather_code": "wmo code"
  },
  "current": {
    "time": "2026-12-15T23:45",
    "interval": 900,
    "temperature_2m": 5.5,
    "relative_humidity_2m": 65,
    "weather_code": 2
  }
}
```

これが **JSON** という形式です。Web API の多くが、この形でデータを返します。

- `{ }` で囲んだものが1つのまとまり（オブジェクト）
- 中身は `"名前": 値` の組を `,` で区切って並べる
- 値には、数・文字列（`" "` で囲む）・別のまとまりなどを入れられる

ほしい値は、`current` のまとまりの中にあります。`current` の中の `temperature_2m` が気温、`relative_humidity_2m` が湿度、`weather_code` が天気コードです。JavaScript を書いたことがあれば、`doc.current.temperature_2m` のようにたどる感覚と同じです。

天気コードは、世界気象機関（WMO）が決めた番号で、0 が快晴、3 がくもり、61〜67 が雨、というように天気の種類を表します。番号を「晴れ」「雨」などの言葉に直す処理は、`main.cpp` に用意してあります。

### ArduinoJsonで値を取り出す

M5Stack が受け取る JSON は、ただの長い文字列です。ここから値を取り出すために、**ArduinoJson** というライブラリを使います。テンプレートの `platformio.ini` に登録してあるので、自分で入れる必要はありません。

使い方は、2段階です。

```cpp
JsonDocument doc;
deserializeJson(doc, body);  // 1. 文字列（body）を読み取って、doc に入れる

float t = doc["current"]["temperature_2m"];  // 2. 名前をたどって値を取り出す
```

`deserializeJson()` で文字列を読み取ると、`doc["名前"]` の形で値を取り出せるようになります。まとまりの中のまとまりは、`["current"]["temperature_2m"]` のように続けてたどります。

---

## 外の天気を取得する

### fetchWeather の約束

```cpp title="src/iot.cpp"
// Open-Meteo の Web API から、config.h の緯度・経度の、今の天気を取得して out に入れる。
// 取得できたら true、失敗したら false を返す。
bool fetchWeather(Weather& out) {
  // ここを書く
  NOT_WRITTEN("Web APIから情報を取る");
  return false;
}
```

`Weather` は、`include/iot.h` で決めている入れ物です。

```cpp title="include/iot.h（抜粋）"
struct Weather {
  float temperature = NAN;  // 気温（℃）
  float humidity = NAN;     // 湿度（%）
  int code = -1;            // 天気の種類（WMOの天気コード）
  bool ok = false;          // 取得できたら true
};
```

章「センサーを読む」の `Reading` と同じ作りです。取得できたら `ok` を `true` にします。

### 場所を決める

天気を調べる場所は、`include/config.h` の緯度・経度で決めます。初期値は東京駅です。

```cpp title="include/config.h"
// 外の天気を調べる場所の緯度・経度（章「Web APIから情報を取る」）。初期値は東京駅
#define LATITUDE 35.6812
#define LONGITUDE 139.7671
```

自分の住んでいるあたりに変えてみましょう。Google マップで場所を右クリックすると、いちばん上に `35.6812, 139.7671` のような数字が出ます。前が緯度、後ろが経度です。

ただし、緯度・経度は住んでいる場所を表す情報でもあります。このあと、リポジトリを公開したり、測った値をインターネットに送ったりすることを考えると、自宅のピンポイントではなく、**最寄り駅や市役所くらいの大まかな場所**にしておくのがおすすめです。天気を調べるには、それで十分です。

### 書いてみる

```cpp title="src/iot.cpp"
bool fetchWeather(Weather& out) {
  char url[256];
  snprintf(url, sizeof(url),
           "http://api.open-meteo.com/v1/forecast?latitude=%.4f&longitude=%.4f"
           "&current=temperature_2m,relative_humidity_2m,weather_code",
           LATITUDE, LONGITUDE);

  HTTPClient http;
  http.setTimeout(5000);
  if (!http.begin(url)) return false;
  int status = http.GET();
  if (status != 200) {
    Serial.printf("天気を取得できませんでした（%d）\n", status);
    http.end();
    return false;
  }
  String body = http.getString();
  http.end();

  JsonDocument doc;
  DeserializationError error = deserializeJson(doc, body);
  if (error) {
    Serial.printf("天気のデータを読めませんでした（%s）\n", error.c_str());
    return false;
  }
  JsonObject current = doc["current"];
  if (current.isNull()) return false;

  out.temperature = current["temperature_2m"] | NAN;
  out.humidity = current["relative_humidity_2m"] | NAN;
  out.code = current["weather_code"] | -1;
  out.ok = true;
  Serial.printf("外の天気: %.1f℃ %.0f%%（コード %d）\n", out.temperature, out.humidity, out.code);
  return true;
}
```

長く見えますが、やっていることは3つです。

**1. URL を組み立てる**

`snprintf()` は、`%.4f` のところに数を当てはめて、文字列を作る関数です。`%.4f` は「小数点以下4桁まで」という意味で、`LATITUDE` と `LONGITUDE` の値がここに入ります。C++ では、文字列を `" "` で区切って並べて書くと、1つの文字列としてつながります。長い URL を2行に分けて書いているのはそのためです。

**2. HTTP で URL を送り、返事を受け取る**

| 行 | していること |
|---|---|
| `HTTPClient http;` | HTTP でやりとりする道具を用意する |
| `http.setTimeout(5000);` | 返事を待つのは5秒まで、と決める |
| `http.begin(url)` | 送り先の URL を決める |
| `http.GET()` | URL を送って、返事を待つ。返事の状態を表す番号（ステータスコード）が返る |
| `http.getString()` | 返ってきた本文（JSON）を文字列で受け取る |
| `http.end()` | やりとりを終えて、片付ける |

ステータスコードの `200` は「うまくいった」という意味です。200 以外のときは、失敗として `false` を返します。

**3. JSON から値を取り出す**

`current["temperature_2m"] | NAN` の `|` は、ArduinoJson の書き方で、「値がなかったり、数でなかったりしたら、右の値を使う」という意味です。API の返事に気温が入っていなかったときは、`NAN`（数ではない、という印）が入ります。

### 呼び出す間隔

`main.cpp` は、Wi-Fi につながっているときに、`isTimeTo` で10分ごとに `fetchWeather()` を呼んでいます。

```cpp title="src/main.cpp（抜粋）"
  static uint32_t lastWeather = (uint32_t)(0 - WEATHER_INTERVAL_MS);
  if (wifiReady && isTimeTo(lastWeather, WEATHER_INTERVAL_MS)) {
    Weather next;
    if (fetchWeather(next)) {  // iot.cpp の fetchWeather
      weather = next;
      mainDirty = true;
    } else {
      // 失敗したら、1分後にもう一度
      lastWeather = millis() - WEATHER_INTERVAL_MS + 60000;
    }
  }
```

部屋は5秒ごとに測るのに、天気は10分ごとです。理由は2つあります。

- **天気はそんなに速く変わらない**。Open-Meteo の今の値は、15分ごとに更新されます（返事の `"interval": 900` は900秒、つまり15分という意味です）。それより細かく問い合わせても、同じ値が返ってくるだけです
- **API に負担をかけない**。無料の API は、提供している人たちの好意で動いています。Open-Meteo の無料枠には、1日あたりの回数の上限もあります。必要以上に呼ばないのは、API を使う側のマナーです

:::tip[ワークショップで使うとき]
会場では、参加者全員の M5Stack が同じインターネットの出入り口から API を呼ぶことになります。10分ごとなら、30台でも1日4,320回で、上限（2026年12月時点で1日10,000回）には余裕があります。テストのために `WEATHER_INTERVAL_MS` を短くしたときは、確かめ終わったら元に戻すよう、声をかけておきましょう。
:::

### 確かめる

書き込むと、Wi-Fi につながってすぐに天気を取得し、画面の下のほうに外の天気が出ます。

```text title="画面"
外  5.5℃  65%  晴れ時々くもり
```

シリアルモニターにも、取得した値が出ます。

```text title="シリアルモニター"
外の天気: 5.5℃ 65%（コード 2）
```

部屋の値と比べてみてください。冬なら、外の湿度の数字は部屋と大きく違わなくても、気温が低いぶん、空気に含まれる水分の量はずっと少ないはずです。窓を開けて換気すると部屋が乾燥しやすいのは、このためです。

お知らせ欄は「topicFor をまだ書いていません」に変わります。

---

## 失敗したときの扱い

インターネットの向こうとやりとりする処理は、**いつか必ず失敗する**ものとして書きます。失敗の仕方は、大きく3つあります。

| 失敗の仕方 | 例 | `fetchWeather` での扱い |
|---|---|---|
| つながらない | Wi-Fi はつながっているが、その先のインターネットが切れている | `http.GET()` がマイナスの番号を返す → `false` |
| 返事が遅い | API のサーバーが混んでいる | 5秒で待つのをやめる → `false` |
| 返事の形が違う | URL の書き間違い、API の仕様変更 | ステータスコードが200以外、または JSON が読めない → `false` |

どの場合も、`fetchWeather` は `false` を返すだけで、プログラムは止まりません。`main.cpp` は、前回取得できた天気をそのまま表示し続け、1分後にもう一度試します。

`http.setTimeout(5000)` の5秒は、`fetchWeather` が `loop()` を止めてしまう時間の上限でもあります。`http.GET()` は、返事が来るまで待つ関数だからです。前の章までは「待たない」書き方にこだわってきましたが、HTTP のやりとりは、待たない形で書くとかなり複雑になります。この本では、**待つ時間に上限を決める**ことで、止まる時間を短く抑えています。

### わざと失敗させてみる

失敗したときの動きも、一度確かめておきましょう。URL の `temperature_2m` を、わざと `temprature_2m`（e が1つ足りない）に書き換えて書き込みます。

```text title="シリアルモニター"
天気を取得できませんでした（400）
```

`400` は「送ってきた条件がおかしい」という意味のステータスコードです。画面の天気は「外  --」のままで、部屋の測定やボタンはふつうに動きます。確かめたら、正しい綴りに戻しておいてください。

ブラウザで同じ間違った URL を開くと、`"reason"` のところに、何がおかしいのかが書かれています。API がうまく動かないときは、まずブラウザで URL を開いてみるのが近道です。

---

## 深掘り: なぜ HTTPS ではなく HTTP なのか

ブラウザでは、多くのサイトが `https://` で始まります。HTTPS は、やりとりを暗号化して、途中で盗み見られたり書き換えられたりしないようにした HTTP です。

この章では、仕組みをわかりやすくするために、暗号化しない `http://` を使っています。天気の情報は誰に見られても困らないので、今回は大きな問題になりません。

一方で、パスワードや、家の中の様子がわかるデータを送るときは、暗号化が欠かせません。ESP32 でも HTTPS は使えますが、相手のサーバーが本物かを確かめるための「証明書」を用意する必要があります。その方法は、章「IoTのセキュリティ」で MQTT を例に説明します。

---

## この章のまとめ

- Web API は、URL を送るとプログラム向けのデータ（多くは JSON）を返してくれる
- ArduinoJson で JSON の文字列を読み取り、`["名前"]` をたどって値を取り出す
- API は必要な間隔で呼ぶ。天気なら10分ごとで十分で、API の負担も減らせる
- 通信は失敗するものとして書く。待つ時間に上限を決め、失敗しても止まらずに、あとでやり直す

次の章では、いよいよ測った値をインターネットに送ります。使うのは、IoT でよく使われる MQTT という仕組みです。
