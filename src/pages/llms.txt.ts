// AI 向けのサイトの目次（https://llmstxt.org/ の形式）
// 本と章の一覧を、タイトル・URL・説明文つきで並べる。本文まで読む場合は /llms-full.txt
import type { APIRoute } from 'astro';
import books from '@/data/books.json';
import { SITE, bookUrl, getChapters, absoluteUrl } from '@/utils/seo';

export const GET: APIRoute = async () => {
  const chapters = await getChapters();
  const lines = [
    `# ${SITE.title}`,
    '',
    `> ${SITE.description}`,
    '',
    `運営: ${SITE.publisher.name}（${SITE.publisher.url}）。すべての本は無料で読めます。各本は表紙ページから章の順に読み進める構成です。`,
    '',
    `本文をまとめて読む場合: ${absoluteUrl('/llms-full.txt')}`,
    '',
    '## 本の一覧',
    '',
    ...books.map((b) => `- [${b.title}](${bookUrl(b.slug)}): ${b.summary}`),
  ];
  for (const book of books) {
    lines.push('', `## ${book.title}`, '', book.summary, '');
    for (const c of chapters.get(book.slug) ?? []) {
      lines.push(`- [${c.title}](${c.url}): ${c.description}`);
    }
  }
  return new Response(`${lines.join('\n')}\n`, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
