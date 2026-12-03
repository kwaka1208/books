// 表紙の文言（CSSで描く表紙 src/components/CoverArt.astro が参照する）
// - title: 1行ずつの配列。{ } で囲んだ部分がアクセントカラーになる
// - caption: 1行ずつの配列
// - accent: アクセントカラー（'blue' | 'coral'）
export type Cover = {
  label: string;
  kicker: string;
  title: string[];
  caption: string[];
  accent?: 'blue' | 'coral';
};

export const COVERS: Record<string, Cover> = {
  'react-2048-tutorial': {
    label: 'ENGINEERING',
    kicker: '「2048」ゲーム開発ではじめる',
    title: ['{React.js} +', 'TypeScript'],
    caption: ['型安全なコードで学ぶ　モダンフロント実践入門'],
  },
  'astro-website-tutorial': {
    label: 'ENGINEERING',
    kicker: 'プロフィールサイト制作ではじめる',
    title: ['{Astro} +', 'GitHub Pages'],
    caption: ['自分のサイトを作って公開するまで'],
  },
  'git-github-tutorial': {
    label: 'ENGINEERING',
    kicker: 'コマンドラインで学ぶバージョン管理',
    title: ['{はじめての}', 'GitとGitHub'],
    caption: ['Windows / Mac / Linux対応'],
  },
  'nodejs-intro': {
    label: 'ENGINEERING',
    kicker: 'サーバーサイドJavaScript',
    title: ['{ゼロから始める}', 'Node.js入門'],
    caption: ['バックエンド開発の基礎を身につける最初の一歩'],
  },
  'dev-env-setup': {
    label: 'ENGINEERING',
    kicker: 'Windows, macOS, Linux対応',
    title: ['{開発環境}', '構築ガイド'],
    caption: ['実践的開発環境をつくる初学者向けガイド'],
  },
  'janken-algorithm': {
    label: 'ENGINEERING',
    kicker: '基礎構文と論理的思考',
    title: ['{じゃんけん} で学ぶ', 'プログラミング'],
    caption: ['身近な遊びを通じてプログラムが動く仕組みを', '楽しく理解する入門書'],
  },
  'pygame-programming': {
    label: 'ENGINEERING',
    kicker: 'Python 2Dゲームプログラミング',
    title: ['{pygame} でゲームを', '作ろう'],
    caption: ['楽しくコードを書きながら学ぶ', '実践的なPython開発入門'],
  },
  'python-with-webapi': {
    label: 'ENGINEERING',
    kicker: 'REST API・JSON データ活用',
    title: ['{Python} でWebAPI', 'を使ってみよう'],
    caption: ['外部サービスと連携しプログラムを拡張する実践手法'],
  },
  'parental-control': {
    label: 'DIGITAL IN DAILY LIFE',
    kicker: 'スマホ・PC・ゲーム機 対応',
    title: ['{子ども} のための', 'デジタル安全設定'],
    caption: ['子どもをネットの危険から守るための', '設定と運用ガイド'],
    accent: 'coral',
  },
};
