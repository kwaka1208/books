// Zenn の本（books/react-2048-tutorial）を Starlight のドキュメントに変換する
// 使い方: node scripts/convert-from-zenn.mjs <Zennの本のディレクトリ>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const src = process.argv[2];
if (!src) {
  console.error('usage: node scripts/convert-from-zenn.mjs <zenn-book-dir>');
  process.exit(1);
}
const outDir = 'src/content/docs/chapters';
mkdirSync(outDir, { recursive: true });

const config = readFileSync(join(src, 'config.yaml'), 'utf8');
const chapters = [...config.matchAll(/^\s+-\s+(\S+)\s*$/gm)].map((m) => m[1]);

chapters.forEach((chapter, i) => {
  let md = readFileSync(join(src, `${chapter}.md`), 'utf8');
  const fm = md.match(/^---\n([\s\S]*?)\n---\n/);
  const title = fm[1].match(/^title:\s*(.+)$/m)[1].trim();
  let body = md.slice(fm[0].length);

  let inCode = false;
  body = body
    .split('\n')
    .map((line) => {
      if (/^\s*```/.test(line)) inCode = !inCode;
      if (inCode) return line;
      // Zenn のメッセージブロック → Starlight の asides
      if (/^:::message alert\s*$/.test(line)) return ':::caution';
      if (/^:::message\s*$/.test(line)) return ':::note';
      if (/^:::details\s+(.+)$/.test(line)) return line.replace(/^:::details\s+(.+)$/, '<details><summary>$1</summary>\n');
      // URL だけの行（Zenn ではリンクカード）→ 通常のリンク
      if (/^https?:\/\/\S+$/.test(line.trim())) return `<${line.trim()}>`;
      return line;
    })
    .join('\n');

  const slug = chapter.replace(/^\d+_/, '');
  const out = `---\ntitle: ${JSON.stringify(title)}\nsidebar:\n  order: ${i + 1}\n---\n${body}`;
  writeFileSync(join(outDir, `${slug}.md`), out);
  console.log(`${chapter}.md -> ${outDir}/${slug}.md`);
});
