// OGP 画像（SNS でシェアされたときの画像）を作るスクリプト
//
//   node scripts/build-og.mjs
//
// 1. src/data/covers.ts の表紙の文言と色から、元データの SVG を design/og/ に書き出す
// 2. その SVG から PNG（1200×630）を public/og/ に書き出す（sharp を使用）
//
// 文言や色を変えたら、covers.ts を直してからこのスクリプトを実行し直す。
// PNG を直接書き換えない。書体はこの順に探すので、どれかが入った環境で実行する:
// Hiragino Sans（macOS）/ Noto Sans CJK JP / Noto Sans JP
import { mkdir, writeFile } from 'node:fs/promises';
import sharp from 'sharp';
import { COVERS, PALETTES, INK } from '../src/data/covers.ts';

const W = 1200;
const H = 630;
const PAD = 80;
const FONT = `'Hiragino Sans', 'Noto Sans CJK JP', 'Noto Sans JP', sans-serif`;
const MONO = `'SF Mono', Menlo, 'DejaVu Sans Mono', monospace`;
const URL_TEXT = 'books.crssrds.jp';

// サイト全体（トップページなど）の画像の文言
const SITE = {
  label: 'PROGRAMMING & IT',
  kicker: 'プログラミング・ITの入門書',
  title: ['{crossroads}', 'books'],
  bg: '#f6f3ec',
};

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// "{React.js} +" → <tspan fill="アクセント">React.js</tspan> +
const titleLine = (line, accent) =>
  line
    .split(/(\{[^}]*\})/)
    .filter(Boolean)
    .map((part) =>
      part.startsWith('{') ? `<tspan fill="${accent}">${esc(part.slice(1, -1))}</tspan>` : esc(part),
    )
    .join('');

// 表紙と同じ並び: 左上にラベル、中ほどに説明とタイトル、左下に下線つきの社名
const textBlock = ({ label, kicker, title }, accent) => `
  <text x="${PAD}" y="${PAD + 24}" font-family="${MONO}" font-size="24" font-weight="600" letter-spacing="2.9">${esc(label)}</text>
  <text x="${PAD}" y="232" font-size="36" font-weight="700">${esc(kicker)}</text>
  ${title
    .map(
      (line, i) =>
        `<text x="${PAD}" y="${336 + i * 98}" font-size="76" font-weight="800" letter-spacing="1">${titleLine(line, accent)}</text>`,
    )
    .join('\n  ')}
  <rect x="${PAD}" y="${H - PAD - 46}" width="212" height="5" fill="${accent}"/>
  <text x="${PAD}" y="${H - PAD}" font-size="28" font-weight="700" letter-spacing="0.5">crossroads inc.</text>`;

const urlText = `<text x="${W - PAD}" y="${H - PAD}" text-anchor="end" font-family="${MONO}" font-size="22" font-weight="600" letter-spacing="1">${URL_TEXT}</text>`;

const svg = (body, bg) => `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <rect width="${W}" height="${H}" fill="${bg}"/>
  <g font-family="${FONT}" fill="${INK}">${body}
  </g>
</svg>
`;

// 本ごとの画像: 表紙の右下の円をそのまま大きくして置く
const bookSvg = (cover) => {
  const p = PALETTES[cover.color];
  return svg(
    `
  <circle cx="1060" cy="500" r="300" fill="${p.shape}"/>${textBlock(cover, p.accent)}
  ${urlText}`,
    p.bg,
  );
};

// サイト全体の画像: 右側に小さな表紙を並べる（文字は入れず、色と形だけ）
const miniCover = (cover, x, y, angle) => {
  const p = PALETTES[cover.color];
  const w = 190;
  const h = 266;
  const id = `clip-${cover.color}`;
  return `
  <g transform="translate(${x} ${y}) rotate(${angle} ${w / 2} ${h / 2})">
    <clipPath id="${id}"><rect width="${w}" height="${h}" rx="8"/></clipPath>
    <rect width="${w}" height="${h}" rx="8" fill="${p.bg}" stroke="${INK}" stroke-opacity="0.12" stroke-width="1.5"/>
    <g clip-path="url(#${id})"><circle cx="${w * 0.73}" cy="${h * 0.83}" r="${w * 0.43}" fill="${p.shape}"/></g>
    <rect x="17" y="20" width="56" height="6" rx="3" fill="${INK}" opacity="0.45"/>
    <rect x="17" y="62" width="104" height="8" rx="4" fill="${INK}" opacity="0.6"/>
    <rect x="17" y="84" width="128" height="15" rx="4" fill="${p.accent}"/>
    <rect x="17" y="109" width="96" height="15" rx="4" fill="${INK}"/>
    <rect x="17" y="${h - 33}" width="62" height="3" fill="${p.accent}"/>
    <rect x="17" y="${h - 24}" width="62" height="6" rx="3" fill="${INK}" opacity="0.7"/>
  </g>`;
};

const siteSvg = () => {
  const picks = ['react-2048-tutorial', 'git-github-tutorial', 'janken-algorithm', 'parental-control'].map(
    (slug) => COVERS[slug],
  );
  const minis = [
    [700, 140, -8],
    [785, 180, -2],
    [870, 130, 5],
    [940, 190, 9],
  ]
    .map(([x, y, a], i) => miniCover(picks[i], x, y, a))
    .join('');
  return svg(`${minis}${textBlock(SITE, PALETTES.sky.accent)}\n  ${urlText}`, SITE.bg);
};

const images = [
  ['site', siteSvg()],
  ...Object.entries(COVERS).map(([slug, cover]) => [slug, bookSvg(cover)]),
];

await mkdir('design/og', { recursive: true });
await mkdir('public/og', { recursive: true });
for (const [name, content] of images) {
  await writeFile(`design/og/${name}.svg`, content);
  await sharp(Buffer.from(content)).png().toFile(`public/og/${name}.png`);
  console.log(`public/og/${name}.png`);
}
