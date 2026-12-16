---
title: "第21章 作品づくり：条件で表示を切り替える"
sidebar:
  order: 21
---

いよいよ「ほんだな」の仕上げです。この章では、第20章で作った仕組みの上に、次の機能を足します。

- 「すべて」「読みたい」「読んだ」の絞り込みボタン（それぞれの冊数つき）
- タイトルや著者での検索
- 読み込み中・失敗・本がない・条件に合う本がない、のときのメッセージ
- 読んだ本の数や評価の平均を、データから計算して表示する「記録」

状態によって表示する内容を切り替えることを「条件付きレンダリング」と呼びます。

この章の完成見本：`steps/21-conditional/`

![完成した「ほんだな」](../../../assets/images/frontend-basics/21-final.png)

## 1. state を増やす

### やること

`js/main.js` の state を、次のように書き換えます。

```js title="work/js/main.js"
// --- 状態（state） ---
let state = {
  status: "loading", // "loading"（読み込み中） / "ready"（準備完了） / "error"（失敗）
  error: "",
  books: [],
  sort: "new",
  filter: "all", // "all" / "want" / "done"
  query: "", // 検索の文字
};
```

### なにが起きたか

画面を作るのに必要な情報を、すべて state に入れました。

| 名前 | 中身 |
|---|---|
| `status` | 読み込みの状態 |
| `error` | 失敗したときのメッセージ |
| `books` | 本の配列 |
| `sort` | 並び順 |
| `filter` | 絞り込み（すべて・読みたい・読んだ） |
| `query` | 検索の文字 |

第18章までは、「読み込み中」や「失敗」のメッセージを、`init` の中で直接 `innerHTML` に入れていました。これも state の一部にすると、「今、何を表示すべきか」をすべて `render` で決められるようになります。

## 2. state から計算できるものは、state に入れない

「絞り込みと検索に合う本の一覧」や「読みたい本の冊数」も、画面に表示します。しかし、これらは state に入れません。

### やること

`js/main.js` の `setState` の下に、次の内容を書き足します。

```js title="work/js/main.js"
// --- state から計算で求められるもの（わざわざ state に入れない） ---
function getVisibleBooks() {
  const query = state.query.trim();
  const filtered = state.books.filter((book) => {
    const matchFilter = state.filter === "all" || book.status === state.filter;
    const matchQuery =
      query === "" || book.title.includes(query) || book.author.includes(query);
    return matchFilter && matchQuery;
  });
  return sortBooks(filtered, state.sort);
}

function getCounts() {
  const done = state.books.filter((book) => book.status === "done").length;
  return { all: state.books.length, want: state.books.length - done, done };
}
```

### なにが起きたか

「表示する本の一覧」は、`books`・`filter`・`query`・`sort` の4つがわかれば、いつでも計算で求められます。もしこれを state に別に入れておくと、本を追加したときに、`books` と「表示する本の一覧」の両方を忘れずに更新しなければなりません。片方だけ更新し忘れると、表示がずれます。

計算で求められるものは、state には入れず、必要になったときに計算します。こうすると、正しい情報のありかがいつも1つだけになり、ずれが起きません。このような値を「派生データ（算出された値）」と呼びます。

`getVisibleBooks` の中の `filter` では、絞り込みと検索の2つの条件を両方満たす本だけを残しています。`includes` は、文字列の中に指定した文字が含まれているかを調べるメソッドです。

## 3. 状態によって表示を切り替える部品

### やること

`js/components.js` の最後に、次の部品を書き足します。

```js title="work/js/components.js"
// メッセージ（読み込み中・エラー・空っぽのとき）
export function Message({ text, isError = false }) {
  return `<p class="list-message ${isError ? "is-error" : ""}">${escapeHTML(text)}</p>`;
}

// 一覧の場所に何を出すかを、状態によって切り替える（条件付きレンダリング）
export function BookListArea({ status, error, books, totalCount }) {
  if (status === "loading") {
    return Message({ text: "読み込み中…" });
  }
  if (status === "error") {
    return Message({ text: error, isError: true });
  }
  if (totalCount === 0) {
    return Message({ text: "まだ本がありません。「本を追加」から登録しましょう。" });
  }
  if (books.length === 0) {
    return Message({ text: "条件に合う本がありません。" });
  }
  return BookList({ books });
}

// 絞り込みボタン
const FILTERS = [
  { value: "all", label: "すべて" },
  { value: "want", label: "読みたい" },
  { value: "done", label: "読んだ" },
];

export function FilterTabs({ filter, counts }) {
  return FILTERS.map(
    (item) => `
      <button type="button" class="button-small" data-filter="${item.value}" aria-pressed="${item.value === filter}">
        ${item.label}<span class="count">${counts[item.value]}</span>
      </button>
    `
  ).join("");
}
```

### なにが起きたか

`BookListArea` は、一覧の場所に「何を表示するか」を、状態によって切り替える部品です。上から順に条件を調べ、当てはまったところで `return` します。

| 条件 | 表示するもの |
|---|---|
| 読み込み中 | 「読み込み中…」 |
| 失敗した | エラーのメッセージ（赤） |
| 本が1冊もない | 「まだ本がありません。…」 |
| 本はあるが、条件に合う本がない | 「条件に合う本がありません。」 |
| それ以外 | 本の一覧 |

「本が1冊もない」と「条件に合う本がない」を分けているのは、利用者が次にすべきことがちがうからです。前者なら本を追加すればよく、後者なら絞り込みや検索を変えればよいのです。このような「空っぽのときの表示」は見落とされがちですが、アプリの使いやすさを大きく左右します。

`{ text, isError = false }` の `= false` は、「`isError` が渡されなかったら `false` にする」という指定（初期値）です。

`FilterTabs` は、3つのボタンを配列から作っています。今選ばれているボタンには `aria-pressed="true"` がつきます。

## 4. 記録を計算して表示する部品

### やること

`js/components.js` の最後に、もう1つ部品を書き足します。

```js title="work/js/components.js"
// 記録（state.books から計算して表示する）
export function StatsPanel({ books }) {
  const doneBooks = books.filter((book) => book.status === "done");
  const wantCount = books.length - doneBooks.length;
  const rated = doneBooks.filter((book) => book.rating > 0);
  const average =
    rated.length === 0
      ? "-"
      : (rated.reduce((sum, book) => sum + book.rating, 0) / rated.length).toFixed(1);

  // 読み終えた日を「2026-01」のような月ごとに数える
  const byMonth = {};
  doneBooks.forEach((book) => {
    if (book.finished) {
      const month = book.finished.slice(0, 7);
      byMonth[month] = (byMonth[month] || 0) + 1;
    }
  });
  const months = Object.keys(byMonth).sort();

  return `
    <div class="stats-cards">
      <p class="stat"><span class="stat-number">${doneBooks.length}</span>読んだ本</p>
      <p class="stat"><span class="stat-number">${wantCount}</span>読みたい本</p>
      <p class="stat"><span class="stat-number">${average}</span>平均の評価</p>
    </div>
    ${
      months.length === 0
        ? ""
        : `<table class="stats-table">
            <caption>月ごとの読んだ本の数</caption>
            <thead><tr><th scope="col">月</th><th scope="col">冊数</th></tr></thead>
            <tbody>
              ${months
                .map((month) => `<tr><th scope="row">${escapeHTML(month)}</th><td>${byMonth[month]}</td></tr>`)
                .join("")}
            </tbody>
          </table>`
    }
  `;
}
```

### なにが起きたか

第4章では、「記録」の表に、月ごとの冊数を手で書きました。今度は、本のデータから計算して作ります。

| 計算 | 書き方 |
|---|---|
| 読んだ本だけ取り出す | `books.filter((book) => book.status === "done")` |
| 評価の合計 | `rated.reduce((sum, book) => sum + book.rating, 0)` |
| 小数点以下1けたの文字にする | `数.toFixed(1)` |
| 「2026-01-12」から「2026-01」を取り出す | `book.finished.slice(0, 7)`（0文字目から7文字分） |
| オブジェクトの名前の一覧 | `Object.keys(byMonth)` |

`byMonth` は、`{ "2026-01": 1, "2026-02": 1, "2026-03": 1 }` のように、月ごとの冊数を数えるためのオブジェクトです。`byMonth[month] || 0` で「まだ数えていない月なら 0」として、1を足しています。

読み終えた日がある本が1冊もなければ、表は表示しません。これも条件付きレンダリングです。

## 5. HTML と CSS を整える

### やること

1. `index.html` の `list-controls` の部分を、次のように書き換えます

```html title="work/index.html"
      <div class="list-controls">
        <div class="filter-tabs" id="filter-tabs" role="group" aria-label="表示する本">
          <!-- ここに JavaScript で絞り込みボタンを並べる -->
        </div>
        <div class="list-tools">
          <input type="search" id="search" placeholder="タイトル・著者で探す" aria-label="タイトル・著者で探す">
          <label>
            並び順
            <select id="sort">
              <option value="new">追加した順</option>
              <option value="title">タイトル順</option>
              <option value="rating">評価の高い順</option>
            </select>
          </label>
        </div>
      </div>
```

2. 「記録」の `<table>` を消して、代わりに次の1行を書きます

```html title="work/index.html"
      <div id="stats-panel">
        <!-- ここに JavaScript で記録を表示する -->
      </div>
```

3. `style.css` の最後に、次の内容を書き足します

```css title="work/style.css"
/* --- 絞り込み・検索・記録 --- */
.filter-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.filter-tabs .button-small[aria-pressed="true"] {
  background-color: var(--color-primary);
  border-color: var(--color-primary);
  color: #ffffff;
}

.count {
  display: inline-block;
  min-width: 1.6em;
  margin-left: 4px;
  font-size: 0.75rem;
  opacity: 0.8;
}

.list-tools {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 16px;
}

input[type="search"] {
  padding: 4px 12px;
  border: 1px solid var(--color-border);
  border-radius: 999px;
  font: inherit;
  background-color: var(--color-surface);
  color: var(--color-text);
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.stat {
  margin: 0;
  padding: 16px;
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  text-align: center;
}

.stat-number {
  display: block;
  font-size: 2rem;
  font-weight: bold;
  color: var(--color-primary);
}
```

### なにが起きたか

第8章で作った「読みたい本だけ表示する」チェックボックスは、絞り込みボタンに置きかえました。

`.filter-tabs .button-small[aria-pressed="true"]` は、「`aria-pressed` が `true` のボタン」を選ぶ属性セレクターです。読み上げソフトに「選ばれている」と伝えるための属性を、そのまま見た目の切り替えにも使っています。クラスを別に用意しなくても、見た目と意味がいつもそろいます。

## 6. render を仕上げる

### やること

1. `js/main.js` の `import` を、次のように書き換えます

```js title="work/js/main.js"
import { showToast } from "./ui.js";
import { sortBooks } from "./utils.js";
import { loadBooks, saveBooks, clearBooks } from "./storage.js";
import { BookListArea, FilterTabs, StatsPanel } from "./components.js";
```

2. `render` を、次のように書き換えます

```js title="work/js/main.js"
// --- state から画面を作る ---
const filterTabs = document.querySelector("#filter-tabs");
const bookList = document.querySelector("#book-list");
const statsPanel = document.querySelector("#stats-panel");

function render() {
  filterTabs.innerHTML = FilterTabs({ filter: state.filter, counts: getCounts() });
  bookList.innerHTML = BookListArea({
    status: state.status,
    error: state.error,
    books: getVisibleBooks(),
    totalCount: state.books.length,
  });
  statsPanel.innerHTML = StatsPanel({ books: state.books });
}
```

3. 「並び順」の処理の部分を、次のように書き換えます

```js title="work/js/main.js"
// --- 絞り込み・検索・並び順 ---
filterTabs.addEventListener("click", (event) => {
  const button = event.target.closest("[data-filter]");
  if (button !== null) {
    setState({ filter: button.dataset.filter });
  }
});

document.querySelector("#search").addEventListener("input", (event) => {
  setState({ query: event.target.value });
});

document.querySelector("#sort").addEventListener("change", (event) => {
  setState({ sort: event.target.value });
});
```

4. `init` を、次のように書き換えます

```js title="work/js/main.js"
// --- ページを開いたときの流れ ---
async function init() {
  render(); // まずは「読み込み中」を表示する
  try {
    const books = await loadBooks();
    setState({ status: "ready", books });
  } catch (error) {
    setState({ status: "error", error: error.message });
  }
}

init();
```

### 結果

- 一覧の上に「すべて 5」「読みたい 2」「読んだ 3」のボタンが並び、押すと絞り込まれます
- 検索欄に「宮沢」と入れると、宮沢賢治の2冊だけが表示されます
- 検索欄に「坊っちゃん」と入れると、「条件に合う本がありません。」と表示されます
- 「読んだ！」を押したり、本を追加・削除したりすると、ボタンの冊数と「記録」の数字が、すぐに変わります
- 「記録」に、読んだ本の数・読みたい本の数・平均の評価と、月ごとの表が表示されます

![条件に合う本がないとき](../../../assets/images/frontend-basics/21-empty.png)

![データから計算した記録](../../../assets/images/frontend-basics/21-stats.png)

### なにが起きたか

`render` は、画面の3つの場所（絞り込みボタン・本の一覧・記録）を、state から作っています。本を1冊追加すると、`setState` → `render` で3か所すべてが作り直されるので、冊数も記録も自動的に正しい数字になります。

もし11〜第14章の作り方だったら、本を追加したときに「一覧にカードを足す」「すべての冊数を1増やす」「読んだ本なら読んだ本の冊数も1増やす」「記録の数字を計算し直す」「月ごとの表の行を探して1増やす（なければ行を足す）」……と、変わる場所をすべて自分で書き換える必要がありました。

`init` では、最初に `render()` を呼んで「読み込み中…」を表示し、読み込みが終わったら `setState` で `status` を `"ready"` にしています。失敗したら `"error"` にします。どの場合も、何を表示するかを決めているのは `BookListArea` です。

これで「ほんだな」は完成です。完成見本 `steps/21-conditional/` と見比べて、動きを確かめておきましょう。

## この章のまとめ

- 画面を作るのに必要な情報は、読み込みの状態も含めて、すべて state に入れます
- state から計算で求められるもの（表示する本の一覧・冊数など）は、state に入れずに計算します
- 状態によって表示を切り替える部品（条件付きレンダリング）で、読み込み中・失敗・空っぽのときの表示を作れます
- データが1か所にあるので、冊数や記録などの集計も、データを数えるだけで作れます

次の章では、ここで作った仕組みの良いところと、まだ残っている問題を整理します。
