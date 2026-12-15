---
title: "画面とボタン"
description: "M5Unifiedライブラリで画面に測定値を描き、ボタンの操作を受け取り、音を鳴らします。マイコンのプログラムの基本形であるsetup()とloop()、画面の座標と文字の描き方、ボタンが押された瞬間の見分け方を説明します。"
sidebar:
  order: 6
---

いよいよ `src/iot.cpp` に最初の関数を書きます。この章で書くのは、画面に測定値を描く `drawReading`、どのボタンが押されたかを調べる `checkButtons`、音を鳴らす `beep` の3つです。

書き終えると、画面のまんなかに「温度」「湿度」「気圧」が並び、ボタンで画面を切り替えたり、音を鳴らしたりできるようになります。まだセンサーをつないでいないので、値は `--` のままです。

---

## マイコンのプログラムは setup() と loop() でできている

関数を書く前に、M5Stack のプログラムがどう動いているかを見ておきましょう。`src/main.cpp` を開いて、`setup()` と `loop()` という2つの関数を探してください。

```cpp title="src/main.cpp（抜粋）"
void setup() {
  auto cfg = M5.config();
  M5.begin(cfg);
  // …画面やスピーカーの準備…
  beginWiFi();  // iot.cpp の beginWiFi
}

void loop() {
  M5.update();
  // iot.cpp の checkButtons: どのボタンが押されたか
  switch (checkButtons()) {
    // …
  }
  // …センサー、Wi-Fi、通信、画面の更新…
}
```

この2つは、Arduino（アルドゥイーノ）という、マイコンのプログラムの書き方の決まりです。

- **`setup()`** は、電源を入れたとき（リセットしたとき）に**1回だけ**呼ばれる。準備をする場所
- **`loop()`** は、`setup()` が終わったあと、**電源が切れるまで何度も繰り返し**呼ばれる

章「IoTのしくみ」で、マイコンのプログラムは終わらない、と説明しました。それを実現しているのが `loop()` です。M5Stack は、`loop()` を1秒間に何百回も呼び出しています。そのたびに、ボタンを調べ、センサーを読み、通信をし、画面を描き直しています。

`iot.cpp` に書く関数は、この `setup()` と `loop()` の中から呼ばれます。`main.cpp` の中で `iot.cpp の` と検索すると、どこで呼ばれているかがわかります。

### M5Unified ライブラリ

`M5.begin()` や `M5.update()` の `M5` は、**M5Unified**（エムファイブ・ユニファイド）というライブラリの入り口です。M5Unified は、M5Stack の画面・ボタン・スピーカー・電源などを、機種の違いを気にせずに使えるようにしてくれます。この本のテンプレートが CoreS3・Core2・Basic の3機種で同じように動くのは、M5Unified のおかげです。

| 書き方 | 使えるもの |
|---|---|
| `M5.Display` | 画面 |
| `M5.BtnA` `M5.BtnB` `M5.BtnC` | ボタンA・B・C |
| `M5.Speaker` | スピーカー |
| `M5.Power` | 電源・電池 |

---

## 画面に測定値を描く

### drawReading の約束

`src/iot.cpp` の `drawReading` を見てみましょう。

```cpp title="src/iot.cpp"
// 部屋の測定値を画面に描く。
// x, y は描きはじめる位置（左上）。
// reading.ok が false のとき（まだ測れていないとき）は、値の代わりに "--" を出す。
void drawReading(const Reading& reading, int x, int y) {
  // ここを書く
  NOT_WRITTEN("画面とボタン");
}
```

この関数は、`main.cpp` の中で、画面のまんなかを描くときに呼ばれます。

```cpp title="src/main.cpp（抜粋）"
  // iot.cpp の drawReading: 部屋の測定値を描く
  drawReading(reading, 12, MAIN_Y + 4);
```

受け取る `reading` は、`include/iot.h` で決めている `Reading` という形のデータです。

```cpp title="include/iot.h（抜粋）"
struct Reading {
  float temperature = NAN;  // 温度（℃）
  float humidity = NAN;     // 湿度（%）
  float pressure = NAN;     // 気圧（hPa）
  bool ok = false;          // 読み取れたら true
};
```

`struct`（構造体）は、いくつかの値をひとまとめにした形です。`reading.temperature` のように `.` でつないで、中の値を取り出します。JavaScript のオブジェクトや、Python のクラスのインスタンスに近いものです。

`NAN` は「数ではない」という特別な値で、まだ測れていない値を表すのに使っています。

:::note[`const Reading&` の意味]
引数の `const Reading& reading` は、C++ 特有の書き方です。`&` は「データをコピーせずに、元のデータをそのまま渡す（参照する）」、`const` は「この関数の中では書き換えない」という意味です。メモリの少ないマイコンでは、大きなデータをいちいちコピーしないために、`const` と `&` を付けて渡すことがよくあります。使うときは、普通の引数と同じように `reading.temperature` と書けば大丈夫です。
:::

### 画面の座標

M5Stack の画面は、横 320 × 縦 240 の点（ピクセル）でできています。位置は、**左上を (0, 0)** として、右に行くほど x が、下に行くほど y が大きくなります。

```text
(0, 0) ────────────── x ──────────────▶ (319, 0)
  │
  y
  │
  ▼
(0, 239)                               (319, 239)
```

テンプレートの画面は、上から次のように分けています。`drawReading` が描くのは、このうち「測定値」の部分です。`x` と `y` には、描きはじめる左上の位置として、(12, 30) が渡されます。

| 場所 | y の範囲 | 内容 | 描くのは |
|---|---|---|---|
| いちばん上の帯 | 0〜23 | 名前・接続状態・時刻 | `main.cpp` |
| まんなか | 26〜179 | **測定値**と外の天気 | **`drawReading`** と `main.cpp` |
| お知らせ欄 | 182〜207 | 知らせ・メッセージ | `main.cpp` |
| いちばん下 | 210〜239 | ボタンの説明 | `main.cpp` |

### まず温度だけ描いてみる

`drawReading` の中身を、次のように書き換えてみましょう。`// ここを書く` と `NOT_WRITTEN(...)` の行は消します。

```cpp title="src/iot.cpp"
void drawReading(const Reading& reading, int x, int y) {
  M5.Display.setFont(&fonts::lgfxJapanGothic_16);
  M5.Display.setTextColor(TFT_WHITE, TFT_BLACK);
  M5.Display.drawString("温度", x, y);
}
```

| 書き方 | 意味 |
|---|---|
| `setFont(&fonts::lgfxJapanGothic_16)` | 文字の形（フォント）を、高さ16ピクセルの日本語のゴシック体にする |
| `setTextColor(TFT_WHITE, TFT_BLACK)` | 文字の色を白、背景の色を黒にする |
| `drawString("温度", x, y)` | 位置 (x, y) に「温度」と描く |

書き換えたら保存して、PROJECT TASKS の自分の環境の **Upload and Monitor** で書き込みます。画面のまんなかの左上に「温度」と出れば成功です。

### 数字を大きく描く

次は、温度の値を描きます。値は `float`（小数）なので、そのままでは画面に描けません。小数を文字列にしてから描きます。

```cpp title="src/iot.cpp"
void drawReading(const Reading& reading, int x, int y) {
  M5.Display.setFont(&fonts::lgfxJapanGothic_16);
  M5.Display.setTextColor(TFT_WHITE, TFT_BLACK);
  M5.Display.drawString("温度", x, y);

  char text[16];
  if (isnan(reading.temperature)) {
    snprintf(text, sizeof(text), "--");
  } else {
    snprintf(text, sizeof(text), "%.1f", reading.temperature);
  }
  M5.Display.setFont(&fonts::FreeSansBold18pt7b);
  M5.Display.drawString(text, x + 60, y);
}
```

`char text[16]` は、16文字分の文字を入れておく場所（文字の配列）です。`snprintf` は、決まった形の文字列を作って、そこに書き込む関数です。`"%.1f"` は「小数点以下1桁の小数」という意味で、`23.456` なら `23.5` という文字列になります。`isnan()` は、値が `NAN`（まだ測れていない）かどうかを調べます。

数字には、英数字用の大きなフォント `FreeSansBold18pt7b` を使っています。日本語のフォントは、たくさんの文字の形を持っているぶん、M5Stack のプログラムの容量を大きく使います。テンプレートでは、日本語のフォントは高さ16ピクセルの1種類だけにして、大きな数字には英数字用のフォントを使い分けています。

書き込むと、「温度」の右に `--` と出ます。センサーをつなぐまでは、`reading.temperature` が `NAN` だからです。

### 3行を同じ形で描く

温度・湿度・気圧の3つを描くのに、同じようなコードを3回書くのは大変です。1行分を描く関数 `drawRow` を作り、それを3回呼ぶようにしましょう。完成形は、次のとおりです。

```cpp title="src/iot.cpp"
static void drawRow(int x, int y, const char* label, float value, const char* unit) {
  auto& d = M5.Display;
  d.setTextDatum(top_left);
  d.setTextColor(TFT_LIGHTGREY, TFT_BLACK);
  d.setFont(&fonts::lgfxJapanGothic_16);
  d.drawString(label, x, y + 12);

  char text[16];
  if (isnan(value)) {
    snprintf(text, sizeof(text), "--");
  } else {
    snprintf(text, sizeof(text), "%.1f", value);
  }
  d.setTextColor(TFT_WHITE, TFT_BLACK);
  d.setFont(&fonts::FreeSansBold18pt7b);
  d.setTextDatum(top_right);
  d.drawString(text, x + 200, y);

  d.setTextColor(TFT_LIGHTGREY, TFT_BLACK);
  d.setFont(&fonts::lgfxJapanGothic_16);
  d.setTextDatum(top_left);
  d.drawString(unit, x + 210, y + 12);
}

void drawReading(const Reading& reading, int x, int y) {
  drawRow(x, y, "温度", reading.temperature, "℃");
  drawRow(x, y + 42, "湿度", reading.humidity, "%");
  drawRow(x, y + 84, "気圧", reading.pressure, "hPa");
}
```

新しく出てきた書き方を見ていきます。

- **`static void drawRow(...)`**: 関数の前の `static` は、「この関数は `iot.cpp` の中だけで使う」という意味です。`main.cpp` からは呼ばない、`drawReading` のための部品なので `static` を付けています
- **`auto& d = M5.Display;`**: `M5.Display` を、短く `d` と呼べるようにしています。`d.drawString(...)` は `M5.Display.drawString(...)` と同じです
- **`setTextDatum(...)`**: `drawString` に渡す位置を、文字のどこに合わせるかを決めます。`top_left` は文字の左上、`top_right` は文字の右上です。数字を `top_right` で描くと、`9.5` でも `1013.2` でも右端がそろい、表のように読みやすくなります

ラベルを `y + 12` に描いているのは、大きな数字と、小さなラベル・単位の下側がそろうようにするためです。1行の高さは42ピクセルにしているので、3行目の気圧は `y + 84` から描きます。

書き込むと、画面のまんなかに3行が並びます。数字や位置を変えて、見た目を自分好みに調整してみてもかまいません。

<!-- 写真: drawReading を書いたあとの画面（温度・湿度・気圧が -- で並んでいる）。実機で撮影して差し替える -->

---

## ボタンを使う

### checkButtons の約束

```cpp title="src/iot.cpp"
// どのボタンが押されたかを調べて、することを返す。
//   ボタンA: 画面を切り替える（ButtonAction::NextPage）
//   ボタンB: 音を鳴らす（ButtonAction::Beep）
//   ボタンC: 今すぐ送る（ButtonAction::SendNow）
//   押されていない: ButtonAction::None
ButtonAction checkButtons() {
  // ここを書く
  NOT_WRITTEN("画面とボタン");
  return ButtonAction::None;
}
```

返す値の `ButtonAction` は、`include/iot.h` で決めている**列挙型**です。

```cpp title="include/iot.h（抜粋）"
enum class ButtonAction { None, NextPage, Beep, SendNow };
```

列挙型は、「この中のどれか」という値を表す型です。`ButtonAction::Beep` のように書きます。数字や文字列で「1なら画面の切り替え、2なら音」と決めるより、書き間違えたときにビルドの段階で気づけるので安全です。

`checkButtons` は「何をするか」を返すだけで、実際に画面を切り替えたり音を鳴らしたりするのは、`main.cpp` の `loop()` です。

```cpp title="src/main.cpp（抜粋）"
  switch (checkButtons()) {
    case ButtonAction::NextPage:
      page = (page + 1) % PAGE_COUNT;
      mainDirty = true;
      break;
    case ButtonAction::Beep:
      beep();  // iot.cpp の beep
      break;
    // …
  }
```

### 押された瞬間を見分ける

`checkButtons` を、次のように書きます。

```cpp title="src/iot.cpp"
ButtonAction checkButtons() {
  if (M5.BtnA.wasPressed()) return ButtonAction::NextPage;
  if (M5.BtnB.wasPressed()) return ButtonAction::Beep;
  if (M5.BtnC.wasPressed()) return ButtonAction::SendNow;
  return ButtonAction::None;
}
```

ボタンの状態を調べる書き方は、いくつかあります。

| 書き方 | true になるとき |
|---|---|
| `isPressed()` | 押している**間ずっと** |
| `wasPressed()` | 押された**瞬間の1回だけ** |
| `wasReleased()` | 離された瞬間の1回だけ |
| `pressedFor(1000)` | 1000ミリ秒（1秒）以上押し続けているとき |

`loop()` は1秒間に何百回も呼ばれるので、`isPressed()` を使うと、ボタンを1回押しただけで何十回も画面が切り替わってしまいます。1回押したら1回だけ動かしたいときは、`wasPressed()` を使います。

ボタンの状態は、`loop()` の最初にある `M5.update()` が、毎回読み取って更新しています。`wasPressed()` が「前回の `M5.update()` からの間に押されたか」を答えられるのは、このおかげです。

### 機種によるボタンの違い

M5Unified は、機種ごとに次の場所をボタンA・B・Cとして扱います。`checkButtons` のコードは、どの機種でも同じです。

| 機種 | ボタンA・B・C |
|---|---|
| Basic | 画面の下にある3つの押しボタン |
| Core2 | 画面の下にある、3つの丸い印の部分（タッチパネルの続き） |
| CoreS3 | 画面の下の端（いちばん下の、ボタンの説明が出ている帯） |

CoreS3 は、押しボタンも Core2 のような丸い印もありません。そこでテンプレートの `setup()` で、M5Unified の `M5.setTouchButtonHeight()` を使い、画面の下の端の30ピクセルをボタンとして使うように設定しています。

---

## 音を鳴らす

最後に `beep` です。

```cpp title="src/iot.cpp"
void beep() {
  M5.Speaker.tone(2000, 100);  // 2000Hz の音を 100ミリ秒
}
```

`M5.Speaker.tone(周波数, 長さ)` で、決まった高さの音を鳴らします。周波数（Hz）が大きいほど高い音です。`tone(440, 300)` なら、時報の「ポッ」に近い、ラの音が0.3秒鳴ります。

`tone` は、音を鳴らし始めるとすぐに戻ってきます。音が鳴り終わるのを待たないので、音が鳴っている間も、`loop()` はほかの仕事を続けられます。

---

## 動きを確かめる

3つの関数を書いたら、書き込んで確かめましょう。

- 画面のまんなかに、「温度」「湿度」「気圧」と `--` が並ぶ
- **ボタンA** で、「機器の情報」の画面（機器ID・グループ名など）に切り替わる。もう一度押すと戻る
- **ボタンB** で、「ピッ」と音が鳴る
- **ボタンC** で、お知らせ欄に「MQTTにつながっていません」と出る（送る機能は、章「MQTTでデータを送る」で作る）

お知らせ欄の黄色い表示は、「beginSensor をまだ書いていません」に変わります。この章の関数を書き終えたので、次の章で書く関数に進んだのです。

:::tip[ビルドでエラーが出たら]
ビルドのエラーは、ターミナルに `src/iot.cpp:42:5: error: ...` のように表示されます。`42` が行の番号です。セミコロン `;` の書き忘れ、`{` `}` の対応のずれ、大文字と小文字の違い（`M5.display` ではなく `M5.Display`）がよくある原因です。わからないときは、`answers/06-display-buttons/iot.cpp` と見比べてください。
:::

---

## この章のまとめ

- マイコンのプログラムは、1回だけ動く `setup()` と、ずっと繰り返す `loop()` でできている
- M5Unified の `M5.Display`・`M5.BtnA`〜`C`・`M5.Speaker` で、機種の違いを気にせず画面・ボタン・スピーカーを使える
- 画面は左上が (0, 0)。`setTextDatum` で、文字のどこを位置に合わせるかを決められる
- ボタンは `wasPressed()` で、押された瞬間の1回だけを受け取る

次の章では、センサーをつないで、部屋の温度・湿度・気圧を測ります。
