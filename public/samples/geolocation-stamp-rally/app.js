// 位置情報スタンプラリー（『スタンプラリー制作ではじめる 位置情報Webアプリ』の完成版サンプル）
//
// 位置情報は画面の表示とスタンプの判定にだけ使い、どこにも送信しない。
// 保存するのは「どのスタンプを、いつ押したか」だけで、位置そのものは保存しない。

// ---------------------------------------------------------------
// 設定
// ---------------------------------------------------------------

// 精度（誤差の半径）がこれより大きいときは、スタンプの判定をしない（メートル）
const ACCURACY_LIMIT = 50;

// localStorage に保存するときの名前
const STORAGE_KEY = 'geolocation-stamp-rally';

// URL の末尾に ?demo を付けると、地図をクリックした場所を現在地として扱う（外に出ずに試すため）
const DEMO_MODE = new URLSearchParams(location.search).has('demo');

// ---------------------------------------------------------------
// 画面の部品
// ---------------------------------------------------------------

const el = {
  title: document.getElementById('title'),
  description: document.getElementById('description'),
  intro: document.getElementById('intro'),
  start: document.getElementById('start'),
  status: document.getElementById('status'),
  progress: document.getElementById('progress'),
  stamps: document.getElementById('stamps'),
  reset: document.getElementById('reset'),
  dialog: document.getElementById('dialog'),
  dialogMark: document.getElementById('dialog-mark'),
  dialogTitle: document.getElementById('dialog-title'),
  dialogText: document.getElementById('dialog-text'),
};

// ---------------------------------------------------------------
// アプリの状態
// ---------------------------------------------------------------

let rally; // checkpoints.json の中身
let stamped = loadStamps(); // 押したスタンプ { チェックポイントのid: 押した時刻 }
let current = null; // いまの位置 { lat, lng, accuracy }

// ---------------------------------------------------------------
// 地図（Leaflet と地理院タイル）
// ---------------------------------------------------------------

const map = L.map('map');

L.tileLayer('https://cyberjapandata.gsi.go.jp/xyz/std/{z}/{x}/{y}.png', {
  maxZoom: 18,
  // 地理院タイルを使うときは、出典の表記が必要
  attribution: '<a href="https://maps.gsi.go.jp/development/ichiran.html" target="_blank" rel="noopener">地理院タイル</a>',
}).addTo(map);

const checkpointMarkers = new Map(); // id → マーカー
let positionMarker = null; // 現在地の印
let accuracyCircle = null; // 精度の範囲を表す円

// ---------------------------------------------------------------
// 距離の計算（ハバーサイン式）
// 地球を半径 6,371km の球とみなして、2地点間の距離をメートルで返す
// ---------------------------------------------------------------

function distanceInMeters(lat1, lng1, lat2, lng2) {
  const R = 6371000;
  const toRad = (deg) => (deg * Math.PI) / 180;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(a));
}

function formatDistance(meters) {
  if (meters < 1000) return `${Math.round(meters)}m`;
  return `${(meters / 1000).toFixed(1)}km`;
}

// ---------------------------------------------------------------
// 保存（localStorage）
// ---------------------------------------------------------------

function loadStamps() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) ?? {};
  } catch {
    return {};
  }
}

function saveStamps() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(stamped));
}

// ---------------------------------------------------------------
// 表示
// ---------------------------------------------------------------

function setStatus(message, level = 'info') {
  el.status.textContent = message;
  el.status.classList.toggle('is-warning', level === 'warning');
  el.status.classList.toggle('is-error', level === 'error');
}

function checkpointIcon(checkpoint) {
  return L.divIcon({
    className: '',
    html: `<div class="checkpoint-icon${stamped[checkpoint.id] ? ' is-stamped' : ''}">${checkpoint.mark}</div>`,
    iconSize: [34, 34],
    iconAnchor: [17, 17],
  });
}

function addCheckpointsToMap() {
  const bounds = [];
  for (const checkpoint of rally.checkpoints) {
    const popup = document.createElement('div');
    const name = document.createElement('strong');
    name.textContent = checkpoint.name;
    const note = document.createElement('p');
    note.textContent = checkpoint.note;
    popup.append(name, note);

    const marker = L.marker([checkpoint.lat, checkpoint.lng], { icon: checkpointIcon(checkpoint) })
      .bindPopup(popup)
      .addTo(map);
    // スタンプが押される範囲を薄い円で示す
    L.circle([checkpoint.lat, checkpoint.lng], {
      radius: rally.radius,
      color: '#47720f',
      weight: 1,
      fillOpacity: 0.08,
    }).addTo(map);

    checkpointMarkers.set(checkpoint.id, marker);
    bounds.push([checkpoint.lat, checkpoint.lng]);
  }
  map.fitBounds(bounds, { padding: [30, 30] });
}

// スタンプ台紙を描き直す
function renderStamps() {
  el.stamps.replaceChildren();

  // 現在地がわかっていれば、近い順に並べる
  const list = rally.checkpoints.map((checkpoint) => ({
    checkpoint,
    distance: current
      ? distanceInMeters(current.lat, current.lng, checkpoint.lat, checkpoint.lng)
      : null,
  }));
  if (current) list.sort((a, b) => a.distance - b.distance);

  for (const { checkpoint, distance } of list) {
    const item = document.createElement('li');
    item.className = 'stamp';
    if (stamped[checkpoint.id]) item.classList.add('is-stamped');

    const mark = document.createElement('div');
    mark.className = 'stamp-mark';
    mark.textContent = checkpoint.mark;
    mark.setAttribute('aria-hidden', 'true');

    const body = document.createElement('div');
    const name = document.createElement('p');
    name.className = 'stamp-name';
    name.textContent = checkpoint.name;
    const info = document.createElement('p');
    info.className = 'stamp-info';
    if (stamped[checkpoint.id]) {
      const time = new Date(stamped[checkpoint.id]);
      info.textContent = `スタンプ済み（${time.toLocaleString('ja-JP', { month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit' })}）`;
    } else if (distance !== null) {
      info.textContent = `あと ${formatDistance(distance)}`;
    } else {
      info.textContent = 'まだ押していません';
    }
    body.append(name, info);

    item.append(mark, body);
    el.stamps.append(item);
  }

  const count = Object.keys(stamped).length;
  el.progress.textContent = `${count} / ${rally.checkpoints.length}`;
}

function showDialog(mark, title, text) {
  el.dialogMark.textContent = mark;
  el.dialogTitle.textContent = title;
  el.dialogText.textContent = text;
  if (!el.dialog.open) el.dialog.showModal();
}

// ---------------------------------------------------------------
// 位置が届いたときの処理
// ---------------------------------------------------------------

function updatePosition(lat, lng, accuracy) {
  current = { lat, lng, accuracy };

  // 地図の現在地の印と、精度の円を更新する
  if (!positionMarker) {
    accuracyCircle = L.circle([lat, lng], { radius: accuracy, color: '#1d5fae', weight: 1, fillOpacity: 0.12 }).addTo(map);
    positionMarker = L.circleMarker([lat, lng], { radius: 8, color: '#fff', weight: 3, fillColor: '#1d5fae', fillOpacity: 1 }).addTo(map);
    // 最初の1回だけ、現在地とチェックポイントがすべて見える範囲に地図を合わせる
    const bounds = rally.checkpoints.map((checkpoint) => [checkpoint.lat, checkpoint.lng]);
    map.fitBounds([...bounds, [lat, lng]], { padding: [30, 30], maxZoom: 17 });
  } else {
    positionMarker.setLatLng([lat, lng]);
    accuracyCircle.setLatLng([lat, lng]).setRadius(accuracy);
  }

  // 精度が低いときは、誤ってスタンプを押さないよう判定しない
  if (accuracy > ACCURACY_LIMIT) {
    setStatus(`位置の誤差が大きいため（約${Math.round(accuracy)}m）、判定を待っています。空の見える場所へ移動してみてください。`, 'warning');
  } else {
    setStatus(`現在地を確認しています（誤差 約${Math.round(accuracy)}m）`);
    checkArrival();
  }
  renderStamps();
}

// チェックポイントに着いたかどうかを判定する
function checkArrival() {
  for (const checkpoint of rally.checkpoints) {
    if (stamped[checkpoint.id]) continue;
    const distance = distanceInMeters(current.lat, current.lng, checkpoint.lat, checkpoint.lng);
    if (distance <= rally.radius) {
      stamp(checkpoint);
    }
  }
}

function stamp(checkpoint) {
  stamped[checkpoint.id] = Date.now();
  saveStamps();
  checkpointMarkers.get(checkpoint.id).setIcon(checkpointIcon(checkpoint));
  // 対応している端末では、短く振動させる
  if (navigator.vibrate) navigator.vibrate(200);

  const count = Object.keys(stamped).length;
  if (count === rally.checkpoints.length) {
    showDialog('祝', 'ゴール！', `${rally.checkpoints.length}か所すべてのスタンプが集まりました。おつかれさまでした。`);
  } else {
    showDialog(checkpoint.mark, `${checkpoint.name} に到着！`, `${checkpoint.note}（${count} / ${rally.checkpoints.length}）`);
  }
}

// ---------------------------------------------------------------
// 位置情報の取得
// ---------------------------------------------------------------

function start() {
  el.intro.hidden = true;

  if (DEMO_MODE) {
    setStatus('デモモード: 地図をクリックした場所を現在地として扱います。');
    map.on('click', (event) => updatePosition(event.latlng.lat, event.latlng.lng, 5));
    return;
  }

  if (!('geolocation' in navigator)) {
    setStatus('このブラウザは位置情報に対応していません。', 'error');
    return;
  }
  // 位置情報は https か localhost のページでしか使えない
  if (!window.isSecureContext) {
    setStatus('位置情報を使うには、https のページで開いてください。', 'error');
    return;
  }

  setStatus('現在地を取得しています…');
  navigator.geolocation.watchPosition(
    (position) => {
      const { latitude, longitude, accuracy } = position.coords;
      updatePosition(latitude, longitude, accuracy);
    },
    (error) => {
      const messages = {
        [error.PERMISSION_DENIED]: '位置情報の利用が許可されていません。ブラウザや端末の設定で、このページの位置情報を許可してから再読み込みしてください。',
        [error.POSITION_UNAVAILABLE]: '現在地がわかりませんでした。屋外に出るか、端末の位置情報サービスがオンになっているか確認してください。',
        [error.TIMEOUT]: '現在地の取得に時間がかかっています。しばらく待つか、場所を変えてみてください。',
      };
      // 時間切れは追跡を続けながら一時的に起きることがあるので、警告にとどめる
      setStatus(messages[error.code] ?? '現在地を取得できませんでした。', error.code === error.TIMEOUT ? 'warning' : 'error');
    },
    { enableHighAccuracy: true, timeout: 20000, maximumAge: 5000 },
  );
}

function reset() {
  if (!confirm('集めたスタンプをすべて消して、最初からやり直しますか？')) return;
  stamped = {};
  saveStamps();
  for (const checkpoint of rally.checkpoints) {
    checkpointMarkers.get(checkpoint.id).setIcon(checkpointIcon(checkpoint));
  }
  renderStamps();
}

// ---------------------------------------------------------------
// はじめに、チェックポイントのデータを読み込む
// ---------------------------------------------------------------

async function init() {
  try {
    const response = await fetch('checkpoints.json');
    if (!response.ok) throw new Error(response.statusText);
    rally = await response.json();
  } catch {
    setStatus('チェックポイントのデータを読み込めませんでした。ファイルを直接開かず、Webサーバー経由で開いてください。', 'error');
    el.start.disabled = true;
    return;
  }

  document.title = rally.title;
  el.title.textContent = rally.title;
  el.description.textContent = rally.description;
  if (DEMO_MODE) el.start.textContent = 'デモモードではじめる';

  addCheckpointsToMap();
  renderStamps();
  el.start.addEventListener('click', start);
  el.reset.addEventListener('click', reset);
}

init();
