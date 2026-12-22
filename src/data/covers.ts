// 表紙の文言と色（CSSで描く表紙 src/components/CoverArt.astro が参照する）
// - kicker: タイトルの上に置く短い説明
// - title: 1行ずつの配列。{ } で囲んだ部分がアクセントカラーになる
// - color: 表紙の色（下の PALETTES から選ぶ）
// 表紙（CoverArt.astro）と OGP 画像（scripts/build-og.mjs）の両方がここを参照する

// 色の組み合わせ: 背景 / 図形 / アクセント（背景の上で読める濃さ）
export const PALETTES = {
  sky: { bg: '#e3effc', shape: '#c4dcf6', accent: '#1d5fae' },
  lavender: { bg: '#ece7f8', shape: '#d6ccf0', accent: '#5a3ea8' },
  peach: { bg: '#fde8db', shape: '#f8cdb3', accent: '#ad4319' },
  mint: { bg: '#e0f2e7', shape: '#bfe3cc', accent: '#1b7342' },
  sand: { bg: '#f1ece1', shape: '#e0d5bf', accent: '#74561b' },
  lemon: { bg: '#fbf3d0', shape: '#f2e39f', accent: '#7f5c00' },
  lime: { bg: '#ebf4d9', shape: '#d3e7ae', accent: '#47720f' },
  aqua: { bg: '#dcf2f2', shape: '#b3e2e1', accent: '#0d6a6d' },
  rose: { bg: '#fce4ea', shape: '#f5c4d1', accent: '#ab2a50' },
} as const;
export type PaletteName = keyof typeof PALETTES;

// 表紙の文字の色
export const INK = '#202f55';

export type Cover = {
  label: string;
  kicker: string;
  title: string[];
  color: PaletteName;
};

export const COVERS: Record<string, Cover> = {
  'frontend-basics': {
    label: 'ENGINEERING',
    kicker: '読書記録アプリで作ってわかる',
    title: ['{HTML} / {CSS} /', 'JavaScript'],
    color: 'aqua',
  },
  'firebase-hondana': {
    label: 'ENGINEERING',
    kicker: '「ほんだな」をクラウドにつなぐ',
    title: ['{Firebase}', '入門'],
    color: 'peach',
  },
  'react-2048-tutorial': {
    label: 'ENGINEERING',
    kicker: '「2048」ゲーム開発ではじめる',
    title: ['{React.js} +', 'TypeScript'],
    color: 'sky',
  },
  'astro-website-tutorial': {
    label: 'ENGINEERING',
    kicker: 'プロフィールサイト制作ではじめる',
    title: ['{Astro} +', 'GitHub Pages'],
    color: 'lavender',
  },
  'geolocation-stamp-rally': {
    label: 'ENGINEERING',
    kicker: 'スタンプラリー制作ではじめる',
    title: ['{位置情報}', 'Webアプリ'],
    color: 'lime',
  },
  'm5stack-iot-tutorial': {
    label: 'ENGINEERING',
    kicker: '環境モニター制作ではじめる',
    title: ['{M5Stack} ×', 'IoT'],
    color: 'aqua',
  },
  'git-github-tutorial': {
    label: 'ENGINEERING',
    kicker: 'コマンドラインで学ぶバージョン管理',
    title: ['{はじめての}', 'GitとGitHub'],
    color: 'peach',
  },
  'nodejs-intro': {
    label: 'ENGINEERING',
    kicker: 'サーバーサイドJavaScript',
    title: ['{ゼロから始める}', 'Node.js入門'],
    color: 'mint',
  },
  'dev-env-setup': {
    label: 'ENGINEERING',
    kicker: 'Windows・macOS・Linux対応',
    title: ['{開発環境}', '構築ガイド'],
    color: 'sand',
  },
  'janken-algorithm': {
    label: 'ENGINEERING',
    kicker: '基礎構文と論理的思考',
    title: ['{じゃんけん}で学ぶ', 'プログラミング'],
    color: 'lemon',
  },
  'pygame-programming': {
    label: 'ENGINEERING',
    kicker: 'Python 2Dゲームプログラミング',
    title: ['{pygame}で', 'ゲームを作ろう'],
    color: 'lime',
  },
  'python-with-webapi': {
    label: 'ENGINEERING',
    kicker: 'REST API・JSONデータ活用',
    title: ['{Python}で', 'WebAPIを使ってみよう'],
    color: 'aqua',
  },
  'parental-control': {
    label: 'DIGITAL IN DAILY LIFE',
    kicker: 'スマホ・PC・ゲーム機対応',
    title: ['{子ども}のための', 'デジタル安全設定'],
    color: 'rose',
  },
  'python-book': {
    label: 'ENGINEERING',
    kicker: 'Northwind インターン編',
    title: ['作りながら覚える', '{Python}'],
    color: 'sky',
  },
  'rookie-quest': {
    label: 'ENGINEERING',
    kicker: 'Northwind 新人編',
    title: ['現場の文書を読み書きする', '{Rookie Quest}'],
    color: 'mint',
  },
};
