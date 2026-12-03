// 表紙の文言と色（CSSで描く表紙 src/components/CoverArt.astro が参照する）
// - kicker: タイトルの上に置く短い説明
// - title: 1行ずつの配列。{ } で囲んだ部分がアクセントカラーになる
// - color: 表紙の色（CoverArt.astro の PALETTES から選ぶ）
export const PALETTE_NAMES = ['sky', 'lavender', 'peach', 'mint', 'sand', 'lemon', 'lime', 'aqua', 'rose'] as const;
export type PaletteName = (typeof PALETTE_NAMES)[number];

export type Cover = {
  label: string;
  kicker: string;
  title: string[];
  color: PaletteName;
};

export const COVERS: Record<string, Cover> = {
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
};
