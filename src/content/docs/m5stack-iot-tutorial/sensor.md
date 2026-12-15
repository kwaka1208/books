---
title: "センサーを読む"
description: "環境センサーユニット（ENV III / ENV IV）をGrove端子につなぎ、温度・湿度・気圧を読み取ります。センサーとマイコンをつなぐI2Cのしくみ、つながっている部品をアドレスで見分ける方法、読み取れないときの対処を説明します。"
sidebar:
  order: 7
---

いよいよセンサーをつないで、部屋の温度・湿度・気圧を測ります。この章で書くのは、センサーを使えるようにする `beginSensor` と、値を読み取る `readSensor` の2つです。

書き終えると、前の章で `--` だった画面に、本物の値が表示されます。

---

## センサーをつなぐ

M5Stack の電源を切ってから、環境センサーユニット（ENV III または ENV IV）に付いてきた Grove ケーブルで、ユニットと M5Stack の**赤い端子（ポートA）**をつなぎます。コネクタには向きがあるので、無理に押し込まず、形が合う向きで奥まで差し込んでください。

<!-- 写真: ENV Unit を M5Stack のポートAにつないだところ。実機で撮影して差し替える -->

つないだら、USB ケーブルで M5Stack をパソコンにつなぎ、シリアルモニターを開いてください（PROJECT TASKS の自分の環境の **General** → **Monitor**）。リセットボタン（Basic は電源ボタンを1回）を押して、起動し直します。

---

## I2C: 2本の線で部品とやりとりする

M5Stack とセンサーは、**I2C**（アイ・スクエアド・シー）という方式でやりとりします。I2C は、マイコンと、センサーなどの小さな部品をつなぐための、よく使われる方式です。

Grove ケーブルの中には、4本の線が入っています。

| 線 | 役割 |
|---|---|
| SDA | データをやりとりする線 |
| SCL | タイミングを合わせるための線（クロック） |
| 5V | 電源 |
| GND | 電源のマイナス側 |

データのやりとりに使うのは、SDA と SCL の**2本だけ**です。この2本の線に、いくつもの部品をぶら下げられます。環境センサーユニットの中にも、温度・湿度のセンサーと気圧のセンサーの2つが入っていて、どちらも同じ2本の線につながっています。

### アドレスで相手を選ぶ

同じ線に何個も部品がつながっていて、どうやって話す相手を選ぶのでしょうか。I2C では、部品ごとに**アドレス**という番号が決まっています。マイコンは、「0x44 番さん、温度を教えて」のように、アドレスを指定して話しかけます。

`0x44` の `0x` は、16進数の印です。`0x44` は10進数でいえば68です。I2C のアドレスは、16進数で書くのが習慣になっています。

| 部品 | ENV III Unit | ENV IV Unit |
|---|---|---|
| 温度・湿度センサー | SHT30（0x44） | SHT40（0x44） |
| 気圧センサー | QMP6988（0x70） | BMP280（0x76） |

温度・湿度センサーは、どちらのユニットも `0x44` です。違うのは気圧センサーのアドレスなので、**気圧センサーのアドレスを見れば、どちらのユニットがつながっているかがわかります**。この章の `beginSensor` は、この違いを使ってユニットを見分けます。

### つながっている部品を調べる

テンプレートの `main.cpp` は、起動したときに、ポートAにつながっている部品のアドレスを調べて、シリアルモニターに表示しています。これを **I2C スキャン**といいます。アドレス 1 から 126 まで順番に話しかけてみて、返事があったアドレスを並べています。

シリアルモニターで、次のような行を探してください。

```text
I2Cスキャン（SDA=2, SCL=1）: 0x44 0x70
```

この例では、`0x44` と `0x70` から返事があったので、ENV III Unit がつながっていることがわかります。ENV IV Unit なら `0x44 0x76` と出ます。

SDA と SCL の数字は、マイコンのどのピン（端子）がポートAにつながっているかを表していて、機種によって違います。

| 機種 | SDA | SCL | スキャンに出るほかの部品 |
|---|---|---|---|
| CoreS3 | 2 | 1 | なし |
| Core2 | 32 | 33 | なし |
| Basic | 21 | 22 | 0x75 など（本体の中の部品） |

Basic は、本体の中の部品と、ポートAが同じ線を使っています。そのため、電源を管理する部品（0x75）など、本体の中の部品もスキャンに出てきます。センサーのアドレス（0x44 と 0x70 または 0x76）があるかどうかだけを見てください。

「見つかりませんでした」と出たときは、ケーブルが奥まで差し込まれているか、赤い端子（ポートA）につないでいるかを確かめてください。

---

## センサーのライブラリ

センサーとのやりとりの細かい手順（どの順番で何を送ると値が返ってくるか）は、部品ごとに決まっていて、なかなか複雑です。この本では、M5Stack が公開している **M5Unit-ENV** というライブラリを使います。テンプレートの `platformio.ini` に書いてあるので、ビルドのときに自動で入ります。

`src/iot.cpp` のいちばん上にある「使う部品」に、2つのユニットの部品が用意してあります。

```cpp title="src/iot.cpp（抜粋）"
// ENV IV Unit: 温度・湿度センサー SHT40 と、気圧センサー BMP280
static SHT4X sht4;
static BMP280 bmp;
// ENV III Unit: 温度・湿度センサー SHT30 と、気圧センサー QMP6988
static SHT3X sht3;
static QMP6988 qmp;
```

`SHT4X sht4;` は、「SHT40 とやりとりするための道具を1つ作り、`sht4` という名前を付ける」という意味です。`sht4.begin(...)` で準備し、`sht4.update()` で値を読み取り、`sht4.cTemp` で温度を取り出す、というように使います。ほかの3つも、同じような使い方です。

---

## どちらのユニットかを覚えておく

`beginSensor` で見分けた結果を、`readSensor` でも使います。そこで、「つながっているのはどちらか」を覚えておく変数を作ります。「使う部品」のすぐ下（`static PubSubClient mqtt(net);` の行の下）に、次の3行を書き足してください。

```cpp title="src/iot.cpp"
// つながっているのが ENV III と ENV IV のどちらか（beginSensor で決める）
enum class SensorType { None, EnvIII, EnvIV };
static SensorType sensorType = SensorType::None;
```

前の章で使った `ButtonAction` と同じ列挙型を、今度は自分で作っています。`None`（まだわからない）・`EnvIII`・`EnvIV` のどれかを入れておく型 `SensorType` を決め、その型の変数 `sensorType` を作りました。最初は `None` です。

関数の外に書いた変数は、プログラムが動いている間ずっと値を覚えています。`beginSensor` で入れた値を、あとで `readSensor` から読めるのはこのためです。

---

## beginSensor: センサーを見つけて準備する

```cpp title="src/iot.cpp"
// センサーを使えるようにする。ENV III Unit と ENV IV Unit のどちらでもよい。
// 見つかったら true、見つからなかったら false を返す。
// false を返すと、main.cpp が5秒ごとにもう一度呼び出す。
bool beginSensor() {
  // Grove端子（ポートA）の線の番号は、機種によって違う。M5Unified が知っている
  int sda = M5.Ex_I2C.getSDA();
  int scl = M5.Ex_I2C.getSCL();

  // 温度・湿度センサーは、どちらも 0x44 にいる。
  // 気圧センサーのアドレスで、ENV IV（0x76）と ENV III（0x70）を見分ける
  if (bmp.begin(&Wire, BMP280_I2C_ADDR, sda, scl, 400000U)) {
    if (!sht4.begin(&Wire, SHT40_I2C_ADDR_44, sda, scl, 400000U)) {
      Serial.println("温度・湿度センサー（SHT40）が見つかりません");
      return false;
    }
    sht4.setPrecision(SHT4X_HIGH_PRECISION);
    sht4.setHeater(SHT4X_NO_HEATER);
    bmp.setSampling(BMP280::MODE_NORMAL, BMP280::SAMPLING_X2, BMP280::SAMPLING_X16,
                    BMP280::FILTER_X16, BMP280::STANDBY_MS_500);
    sensorType = SensorType::EnvIV;
    Serial.println("ENV IV Unit が見つかりました");
    return true;
  }

  if (qmp.begin(&Wire, QMP6988_SLAVE_ADDRESS_L, sda, scl, 400000U)) {
    if (!sht3.begin(&Wire, SHT3X_I2C_ADDR, sda, scl, 400000U)) {
      Serial.println("温度・湿度センサー（SHT30）が見つかりません");
      return false;
    }
    sensorType = SensorType::EnvIII;
    Serial.println("ENV III Unit が見つかりました");
    return true;
  }

  Serial.println("センサー（ENV III / ENV IV）が見つかりません");
  return false;
}
```

上から順に見ていきます。

### ポートAのピンの番号を聞く

```cpp
  int sda = M5.Ex_I2C.getSDA();
  int scl = M5.Ex_I2C.getSCL();
```

ポートAの SDA と SCL のピンの番号は、機種によって違いました。番号をコードに直接書くと、機種ごとに書き換えなければなりません。M5Unified は、今動いている機種のポートAの番号を知っているので、それを教えてもらいます。`Ex_I2C` の `Ex` は external（外側）、つまり本体の外につなぐための I2C という意味です。

### 返事があるかで見分ける

```cpp
  if (bmp.begin(&Wire, BMP280_I2C_ADDR, sda, scl, 400000U)) {
```

`begin` は、指定したアドレスに話しかけて、返事があれば準備をして `true` を、返事がなければ `false` を返します。渡しているものは次のとおりです。

| 引数 | 意味 |
|---|---|
| `&Wire` | I2C でやりとりするための道具。Arduino に最初から用意されている |
| `BMP280_I2C_ADDR` | BMP280 のアドレス（0x76）。ライブラリが名前を付けてくれている |
| `sda` `scl` | ポートAのピンの番号 |
| `400000U` | やりとりの速さ（1秒間に40万回の区切り）。I2C のよく使われる速さの1つ |

まず `0x76`（BMP280）に話しかけ、返事があれば ENV IV Unit です。返事がなければ、次に `0x70`（QMP6988）に話しかけ、返事があれば ENV III Unit です。どちらからも返事がなければ、センサーはつながっていません。

気圧センサーが見つかったら、同じユニットの中にある温度・湿度センサーも準備します。`setPrecision` や `setSampling` は、測り方の細かい設定です。ここでは、ライブラリの例と同じ設定にしています。

最後に `sensorType` に見分けた結果を入れ、シリアルモニターに知らせて、`true` を返します。

### 見つからなくても止まらない

センサーが見つからないとき、`beginSensor` は `false` を返すだけで、止まりません。`main.cpp` は、`false` が返ってくると、5秒ごとに `beginSensor` を呼び直します。

```cpp title="src/main.cpp（抜粋）"
  if (!sensorReady && (!sensorTried || millis() - lastSensorTry >= 5000)) {
    sensorTried = true;
    lastSensorTry = millis();
    sensorReady = beginSensor();  // iot.cpp の beginSensor
  }
```

そのため、M5Stack の電源を入れたあとでセンサーをつないでも、5秒以内に見つけて測り始めます。「うまくいかなかったら、止まらずに、あとでもう一度試す」。この考え方は、章「Wi-Fiにつなぐ」や章「MQTTでデータを送る」でも、何度も出てきます。

---

## readSensor: 値を読み取る

```cpp title="src/iot.cpp"
// センサーから温度・湿度・気圧を読み取り、out に入れる。
// 読み取れたら true、失敗したら false を返す。
bool readSensor(Reading& out) {
  if (sensorType == SensorType::EnvIV) {
    if (!sht4.update() || !bmp.update()) return false;
    out.temperature = sht4.cTemp;
    out.humidity = sht4.humidity;
    out.pressure = bmp.pressure / 100.0f;  // Pa を hPa にする
  } else if (sensorType == SensorType::EnvIII) {
    if (!sht3.update() || !qmp.update()) return false;
    out.temperature = sht3.cTemp;
    out.humidity = sht3.humidity;
    out.pressure = qmp.pressure / 100.0f;  // Pa を hPa にする
  } else {
    return false;
  }
  out.ok = true;
  return true;
}
```

`beginSensor` で覚えておいた `sensorType` を見て、つながっているユニットの部品から読み取ります。

- `update()` で、センサーから最新の値を読み取る。失敗したら `false` が返るので、そのときは `readSensor` も `false` を返す
- 読み取った値は、`cTemp`（温度。c は摂氏 Celsius）、`humidity`（湿度）、`pressure`（気圧）に入っている

### 単位をそろえる

気圧のライブラリは、値を **Pa**（パスカル）で返します。天気予報でおなじみの **hPa**（ヘクトパスカル）は、Pa の100倍の単位です。`1013.25 hPa = 101325 Pa` なので、100で割って hPa にしています。`100.0f` の `f` は、「`float`（小数）の100」という印です。

### 結果を引数に入れて返す

`readSensor` は、読み取った値を `return` で返すのではなく、引数の `out` に入れています。

```cpp
bool readSensor(Reading& out) {
```

`Reading& out` は、前の章の `const Reading& reading` から `const` を取ったものです。`const` がないので、関数の中で書き換えられます。そして `&` が付いているので、書き換えた結果が、呼び出した側（`main.cpp`）の変数にそのまま残ります。

こうすると、「読み取れたか（`true` / `false`）」を戻り値で、「読み取った値」を引数で、と2つのことを同時に返せます。Arduino のライブラリでは、よく使われる書き方です。

---

## 動きを確かめる

書き込んで確かめましょう。シリアルモニターには、次のように出ます。

```text
I2Cスキャン（SDA=2, SCL=1）: 0x44 0x70
ENV III Unit が見つかりました
```

画面のまんなかには、部屋の温度・湿度・気圧が表示されます。センサーに息を吹きかけたり、指で包んだりすると、温度や湿度が上がっていくのがわかります。

ただし、数字がちらちらと細かく揺れて、画面が落ち着かないはずです。これは、`loop()` が呼ばれるたびに、つまり1秒間に何十回も測り直して、そのたびに描き直しているからです。次の章で、決まった間隔で測るように直します。

お知らせ欄は、「isTimeTo をまだ書いていません」に変わります。

### 測れないとき

| シリアルモニターの表示 | 原因と対処 |
|---|---|
| `I2Cスキャン …: 見つかりませんでした` | ケーブルが抜けている・奥まで差さっていない。赤い端子（ポートA）以外につないでいる |
| スキャンにはアドレスが出るのに、「センサー（ENV III / ENV IV）が見つかりません」 | 対応していない ENV Unit（ENV Pro など）の可能性。章「準備するもの」の表で確かめる |
| 「見つかりました」と出るのに、画面の値が `--` のまま | ENV II Unit など、気圧センサーのアドレスは同じでも中の部品が違うユニットの可能性。ENV III か ENV IV に替える |
| 「beginSensor をまだ書いていません」のまま | 書いたファイルを保存していない。または、書き込む前のプログラムが動いている |

### 温度が高めに出るとき

M5Stack の本体は、動いているとほんのり温かくなります。センサーを本体にくっつけて置くと、その熱で温度が実際より高めに、湿度が低めに出ることがあります。正確に測りたいときは、ケーブルを伸ばして、センサーを本体から少し離して置いてください。

---

## この章のまとめ

- I2C は、SDA と SCL の2本の線で、いくつもの部品とやりとりする方式。部品はアドレスで選ぶ
- I2C スキャンで、つながっている部品のアドレスがわかる。気圧センサーのアドレスで、ENV III と ENV IV を見分けられる
- ポートAのピンの番号は機種によって違うので、M5Unified の `M5.Ex_I2C` に聞く
- 見つからないときは止まらずに `false` を返し、あとでもう一度試す
- 引数に `&` を付けると、関数の中で入れた値を、呼び出した側に返せる

次の章では、測る間隔を決めて、画面のちらつきを直します。
