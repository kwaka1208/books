---
title: "第14章 作品づくり：タイマーと、あとから動く処理"
sidebar:
  order: 14
---

ここまでの JavaScript は、「ボタンが押されたら、すぐに何かをする」ものでした。この章では、「3秒後に何かをする」「1秒ごとに何かをする」という、時間を使った処理を作ります。

作るのは、数秒で消える「お知らせ」と、読書時間を計る「読書タイマー」です。

この章の完成見本：`steps/14-js-timer/`

## 1. 数秒で消えるお知らせ（トースト）

本を追加したときに、画面の右下に「追加しました」というお知らせを出し、3秒後に自動で消えるようにします。このようなお知らせは、パンが焼けてトースターから飛び出すように現れることから「トースト」と呼ばれます。

### やること

1. `index.html` の `<footer>` の直前に、お知らせを出す場所を書き足します

```html title="work/index.html"
  <div class="toast-area" id="toast-area" aria-live="polite"></div>

  <footer class="site-footer">
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 数秒で消えるお知らせ（トースト） --- */
.toast-area {
  position: fixed;
  right: 20px;
  bottom: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  z-index: 10;
}

.toast {
  padding: 12px 20px;
  border-radius: 8px;
  background-color: #2b2b2b;
  color: #ffffff;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
  animation: fade-in 0.3s ease both;
}
```

3. `script.js` の最後に、次の内容を書き足します

```js title="work/script.js"
// --- 数秒で消えるお知らせ（トースト） ---
const toastArea = document.querySelector("#toast-area");

function showToast(message) {
  const toast = document.createElement("div");
  toast.className = "toast";
  toast.textContent = message;
  toastArea.append(toast);

  // 3000ミリ秒（3秒）たったら、この関数を実行して、と予約する
  setTimeout(() => {
    toast.remove();
  }, 3000);
}
```

4. 本を追加したときと削除したときに、`showToast` を呼びます。`submit` の処理の中と、`setupCard` の削除の処理の中に、1行ずつ書き足します

```js title="work/script.js"
  formMessage.textContent = `「${book.title}」を追加しました。`;
  showToast(`「${book.title}」を追加しました`);
```

```js title="work/script.js"
      card.remove(); // 要素をページから取り除く
      showToast(`「${title}」を削除しました`);
```

### 結果

本を追加すると、画面の右下に黒いお知らせがふわっと現れ、3秒後に消えます。続けて何冊か追加すると、お知らせがたてに積み重なり、古いものから順に消えていきます。

ページをスクロールしても、お知らせは画面の右下から動きません。

### なにが起きたか

`setTimeout(関数, ミリ秒)` は、「指定した時間がたったら、この関数を実行して」と予約する関数です。1000 ミリ秒が1秒です。

ここで大事なのは、`setTimeout` は「待つ」のではなく「予約する」だけ、ということです。`setTimeout` を呼んだ直後に、プログラムは次の行へ進みます。3秒間、何もできなくなるわけではありません。

`position: fixed;` は、第9章で紹介した「画面を基準に置く」指定です。`right: 20px; bottom: 20px;` で、画面の右下から 20px の位置に固定しています。`z-index: 10;` は重なりの順番で、数が大きいほど手前に表示されます。

`animation: fade-in ...` は、第8章で作った `@keyframes fade-in` を使い回しています。

## 2. 読書タイマー

次は、スタートを押すと1秒ずつ時間が進む、読書タイマーを作ります。

### やること

1. `index.html` の「記録」の `<section>` の直前に、タイマーの `<section>` を書き足します。ヘッダーの `<nav>` にも `<li><a href="#timer">タイマー</a></li>` を足しておきます

```html title="work/index.html"
    <section id="timer" class="section">
      <h2 class="section-title">読書タイマー</h2>
      <div class="timer">
        <p class="timer-display" id="timer-display">00:00</p>
        <p class="timer-buttons">
          <button type="button" class="button" id="timer-start">スタート</button>
          <button type="button" class="button button-ghost" id="timer-stop" disabled>ストップ</button>
          <button type="button" class="button button-ghost" id="timer-reset" disabled>リセット</button>
        </p>
      </div>
    </section>
```

2. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 読書タイマー --- */
.timer {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  padding: 20px;
  text-align: center;
}

.timer-display {
  margin: 0;
  font-size: 3rem;
  font-variant-numeric: tabular-nums; /* 数字の幅をそろえて、表示がガタつかないようにする */
  letter-spacing: 0.05em;
}

.timer-buttons {
  display: flex;
  justify-content: center;
  gap: 8px;
}
```

3. `script.js` の最後に、次の内容を書き足します

```js title="work/script.js"
// --- 読書タイマー ---
const timerDisplay = document.querySelector("#timer-display");
const timerStart = document.querySelector("#timer-start");
const timerStop = document.querySelector("#timer-stop");
const timerReset = document.querySelector("#timer-reset");

let seconds = 0; // 経過した秒数
let timerId = null; // setInterval の予約番号（止めるときに使う）

// 秒数を「05:09」のような形の文字にする
function formatTime(totalSeconds) {
  const minutes = Math.floor(totalSeconds / 60);
  const rest = totalSeconds % 60;
  return String(minutes).padStart(2, "0") + ":" + String(rest).padStart(2, "0");
}

timerStart.addEventListener("click", () => {
  // 1000ミリ秒（1秒）ごとに、この関数を実行して、と予約する
  timerId = setInterval(() => {
    seconds = seconds + 1;
    timerDisplay.textContent = formatTime(seconds);
  }, 1000);

  timerStart.disabled = true;
  timerStop.disabled = false;
  timerReset.disabled = true;
});

timerStop.addEventListener("click", () => {
  clearInterval(timerId); // 予約を取り消す
  timerId = null;

  timerStart.disabled = false;
  timerStop.disabled = true;
  timerReset.disabled = false;

  if (seconds >= 60) {
    showToast(`${Math.floor(seconds / 60)}分読みました。おつかれさまでした`);
  }
});

timerReset.addEventListener("click", () => {
  seconds = 0;
  timerDisplay.textContent = formatTime(seconds);
  timerReset.disabled = true;
});
```

### 結果

「スタート」を押すと、`00:01`、`00:02` と1秒ずつ時間が進みます。動いている間は「スタート」と「リセット」が押せなくなり、「ストップ」だけが押せます。

「ストップ」を押すと時間が止まります。1分以上たってから止めると、「〜分読みました。おつかれさまでした」とお知らせが出ます。「リセット」を押すと `00:00` に戻ります。

![読書タイマーとお知らせ](../../../assets/images/frontend-basics/14-js-timer.png)

### なにが起きたか

`setInterval(関数, ミリ秒)` は、「指定した時間ごとに、この関数をくり返し実行して」と予約する関数です。止めるまで、ずっと実行され続けます。

`setInterval` は、予約の番号を返します。この番号を `clearInterval(番号)` に渡すと、予約を取り消せます。番号をあとで使うので、`let timerId` に入れておきました。`setTimeout` の予約も、同じように `clearTimeout` で取り消せます。

`seconds` と `timerId` は、ボタンの処理をまたいで覚えておく必要があるので、関数の外に `let` で作っています。

`formatTime` では、秒数を「分:秒」の形にしています。

| 書き方 | 意味 |
|---|---|
| `Math.floor(125 / 60)` | 小数点以下を切り捨て（`2`） |
| `125 % 60` | 割り算のあまり（`5`） |
| `String(5).padStart(2, "0")` | 2けたになるまで、左に `"0"` を足す（`"05"`） |

ボタンの `disabled` を切り替えているのは、まちがった操作を防ぐためです。もし動いている間に「スタート」をもう一度押せると、`setInterval` の予約が2つになり、時間が2倍の速さで進んでしまいます。しかも1つ目の予約番号はなくなってしまうので、「ストップ」でも止められなくなります。

:::note
ボタンが3つ、状態が「止まっている」「動いている」「止まっていて、リセットできる」の3つあるだけで、`disabled` の切り替えを毎回3行ずつ書く必要がありました。状態や部品が増えると、この「状態に合わせて、関係するところを全部書き換える」作業はどんどん大変になります。この問題は、第20章以降の大きなテーマです。
:::

## 3. あとから動く処理の順番

時間を使った処理には、ひとつ注意点があります。次のプログラムは、どんな順番で表示されるでしょうか。

```js
console.log("1. はじめ");
setTimeout(() => {
  console.log("2. setTimeout（0ミリ秒後）");
}, 0);
console.log("3. おわり");
```

答えは「1. はじめ」「3. おわり」「2. setTimeout（0ミリ秒後）」の順です。0 ミリ秒後に予約しても、予約した処理は、今実行中のプログラムが最後まで終わってから実行されます。

JavaScript は、一度に1つのことしかできません。予約された処理は「あとでやることリスト」に入れられ、今の仕事が終わってから順番に取り出されます。このしくみは、次の章でくわしく説明します。

## この章のまとめ

- `setTimeout` は「〇ミリ秒後に1回」、`setInterval` は「〇ミリ秒ごとにくり返し」処理を予約します
- 予約は、返ってきた番号を `clearTimeout` / `clearInterval` に渡すと取り消せます
- 予約した処理は、今のプログラムが終わってから実行されます
- 状態に合わせてボタンの `disabled` などを切り替えると、まちがった操作を防げます

これで、JavaScript で「ほんだな」を動かす作品づくりは、ひと区切りです。次の章では、ここまで使ってきた DOM とイベントのしくみを整理します。
