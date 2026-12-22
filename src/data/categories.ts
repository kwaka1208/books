// トップページのカテゴリー（セクション）
// - 並び順のとおりに表示する。books に書いた順に本が並ぶ
// - どのカテゴリーにも入っていない本は、最後の「その他」に表示される
export type Category = {
  id: string; // ページ内リンク用（#web など）
  label: string;
  description: string;
  books: string[]; // 本のスラッグ
};

export const CATEGORIES: Category[] = [
  {
    id: 'web',
    label: 'Web開発',
    description: 'ブラウザで動くアプリやWebサイト、サーバーを作りながら学びます。',
    books: ['frontend-basics', 'react-2048-tutorial', 'astro-website-tutorial', 'geolocation-stamp-rally', 'nodejs-intro'],
  },
  {
    id: 'cloud',
    label: 'クラウド',
    description: 'Google CloudやFirebaseを使って、作ったアプリをクラウドにつなぎます。',
    books: ['firebase-hondana'],
  },
  {
    id: 'iot',
    label: 'IoT・電子工作',
    description: '小さなコンピューターとセンサーで、身の回りのモノをインターネットにつなぎます。',
    books: ['m5stack-iot-tutorial'],
  },
  {
    id: 'python',
    label: 'Pythonではじめるプログラミング',
    description: '身近な題材やゲームを通して、プログラミングの考え方を身につけます。',
    books: ['janken-algorithm', 'pygame-programming', 'python-with-webapi'],
  },
  {
    id: 'northwind',
    label: 'Northwind シリーズ',
    description: '架空のソフトウェア会社 Northwind で、インターン生から新入社員へと働きながら学びます。',
    books: ['python-book', 'rookie-quest'],
  },
  {
    id: 'tools',
    label: '開発環境とツール',
    description: '開発に欠かせない環境づくりと、GitやGitHubの使い方をまとめています。',
    books: ['git-github-tutorial', 'dev-env-setup'],
  },
  {
    id: 'life',
    label: '暮らしのデジタル',
    description: '家庭でデジタル機器を安心して使うための設定を紹介します。',
    books: ['parental-control'],
  },
];
