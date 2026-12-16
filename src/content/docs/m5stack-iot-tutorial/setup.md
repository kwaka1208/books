---
title: "1-3 開発環境を整える"
description: "M5Stackのプログラムを書くための開発環境を用意します。VS Codeと拡張機能PlatformIOのインストール、USBドライバーの確認、M5Stackがパソコンに認識されたかの確かめ方と、認識されないときの対処を説明します。"
sidebar:
  order: 103
---

M5Stack にプログラムを書き込むための道具を、パソコンにそろえます。この節が終わると、M5Stack を USB ケーブルでつないだときに、パソコンから M5Stack が見えるようになります。

インストールには時間がかかるので、機材が届く前に済ませておくのがおすすめです。M5Stack が必要なのは、最後の「M5Stack をつないで確かめる」だけです。

---

## 使う道具

| 道具 | 役割 |
|---|---|
| VS Code | プログラムを書くエディター |
| PlatformIO（VS Code の拡張機能） | プログラムを M5Stack 用に変換（ビルド）し、書き込む。ライブラリも管理する |
| Git | テンプレートから作ったリポジトリを、パソコンに持ってくる |
| Python | PlatformIO が中で使う |

M5Stack のプログラムを書く道具には、ほかに **Arduino IDE** もあります。この本では、PlatformIO を使います。PlatformIO は、使うライブラリとその版を `platformio.ini` というファイルに書いておけるので、テンプレートを使う全員が同じ版のライブラリで進められるからです。

---

## VS Code・Git・Python を入れる

VS Code・Git・Python のインストールは、[開発環境構築ガイド](/dev-env-setup/)で説明しています。まだ入れていないものがあれば、先に済ませてください。

- [Visual Studio Codeのインストール](/dev-env-setup/install-visual-studio-code/)
- [Git のインストール](/dev-env-setup/git/)
- [Python のインストール](/dev-env-setup/python/)

:::caution[Windows では WSL を使わない]
Windows で WSL（Linux の環境）を使って開発している人も、この本では **Windows にそのまま入れた VS Code** を使ってください。WSL の中からは、USB でつないだ M5Stack に直接書き込めないためです。
:::

---

## PlatformIO を入れる

PlatformIO は、VS Code の拡張機能として入れます。

1. VS Code を開き、左端の**拡張機能**のアイコン（四角が4つ並んだアイコン）をクリックする
2. 検索欄に `PlatformIO IDE` と入力する
3. **PlatformIO IDE**（提供元 PlatformIO）の **Install** をクリックする

インストールが始まると、VS Code の右下に進み具合が表示されます。PlatformIO は、このとき中で使う道具をダウンロードするので、数分から十数分かかります。終わると、VS Code を再読み込みするよう求められるので、**Reload Now** をクリックします。

再読み込みすると、VS Code の左端に**アリの顔のアイコン**が増えます。これが PlatformIO のアイコンです。クリックすると、PlatformIO でできることの一覧が出ます。

<!-- スクリーンショット: VS Code の左端の PlatformIO のアイコンと、開いたときの一覧。macOS で撮影して差し替える -->

:::note[インストールが終わらない・失敗するとき]
PlatformIO は、中で Python を使います。インストールに失敗したと表示されたときは、Python が入っているかを確かめてください。

- **macOS**: ターミナルで `python3 --version` を実行し、バージョンが表示されるか確かめる
- **Linux**: `python3` に加えて、`python3-venv` が必要なことがある（Ubuntu なら `sudo apt install python3-venv`）
- **Windows**: Python が見つからないときは、PlatformIO が自分用の Python を用意する。会社や学校のパソコンで、セキュリティソフトがダウンロードを止めていないかも確かめる

直したら、VS Code を一度終了して開き直すと、インストールの続きが始まります。
:::

---

## M5Stack をつないで確かめる

ここからは M5Stack を使います。データ通信ができる USB ケーブルで、M5Stack とパソコンをつないでください。M5Stack の電源が入っていなければ、本体の電源ボタンを押して入れます。

### パソコンから M5Stack が見えるか確かめる

PlatformIO が M5Stack を見つけられるかを確かめます。

1. VS Code の左端の PlatformIO のアイコンをクリックする
2. **PIO Home** の中の **Devices** をクリックする（PIO Home の画面が開き、Devices のタブが表示される）
3. 一覧に、M5Stack が増えているかを見る

M5Stack をつなぐ前と後で一覧を見比べると、どれが M5Stack かがわかります。M5Stack は、パソコンからは**シリアルポート**という通信の出入り口として見えます。名前は、OS と機種によって次のようになります。

| OS | 名前の例 |
|---|---|
| Windows | `COM3`、`COM5` など（数字はパソコンによって違う） |
| macOS | `/dev/cu.usbmodem…`、`/dev/cu.wchusbserial…` など |
| Linux | `/dev/ttyACM0`、`/dev/ttyUSB0` など |

一覧に増えていれば、準備は完了です。次の節で、テンプレートを M5Stack に書き込みます。

### 見えないとき

一覧に何も増えないときは、次の順に確かめてください。

| 確かめること | どうするか |
|---|---|
| ケーブルが充電専用ではないか | 別のケーブルに替えて試す。いちばん多い原因 |
| USB ハブを通していないか | パソコン本体の USB 端子に直接つなぐ |
| ドライバーが必要な機種ではないか | 下の「USB ドライバー」を見る |
| Linux で、ポートを使う権限があるか | 下の「Linux の場合」を見る |

### USB ドライバー

M5Stack の中には、USB の信号を、マイコンが使う信号に変える部品が入っています。機種によっては、この部品を使うために、パソコンに**ドライバー**（部品を動かすためのソフトウェア）が必要です。

| 機種 | USB の部品 | ドライバー |
|---|---|---|
| CoreS3・CoreS3 SE | マイコン（ESP32-S3）が直接 USB を扱う | いらない |
| Core2 | CH9102 | 多くの場合、OS が自動で認識する |
| Basic V2.7 | CH9102 | 多くの場合、OS が自動で認識する |
| 古い Basic・古い Core2 | CP2104 | 必要なことがある |

Core2・Basic で、ケーブルを替えても見えないときは、M5Stack の公式ドキュメントのドライバーのページ（docs.m5stack.com で「USB Driver」と検索）から、自分の OS 用のドライバーを入れてください。どの部品が使われているかは、本体の裏や箱の型番、買ったお店の商品ページで確かめられます。

### Linux の場合

Linux では、一般のユーザーにシリアルポートを使う権限がないことがあります。PlatformIO の公式ドキュメントにある **udev ルール**（99-platformio-udev.rules）を入れ、自分のユーザーを `dialout` グループ（ディストリビューションによっては `uucp` グループ）に加えてから、ログインし直してください。

```bash
sudo usermod -aG dialout $USER
```

---

## この節のまとめ

- M5Stack のプログラムは、VS Code の拡張機能 PlatformIO で書き、ビルドして書き込む
- PlatformIO は、使うライブラリの版をファイルで決めておけるので、全員が同じ環境で進められる
- M5Stack は、パソコンからシリアルポートとして見える。PIO Home の Devices で確かめられる
- 見えないときは、まずケーブルを疑う。次にドライバーと、Linux ではポートの権限を確かめる

次の節では、テンプレートから自分のリポジトリを作り、M5Stack に初めてプログラムを書き込みます。
