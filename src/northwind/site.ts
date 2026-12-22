// Northwind Developers（Rookie Quest に出てくる架空の会社のサイト）の共通の部品
export const SITE_NAME = 'Northwind Developers';
// Northwind Developers を置く場所（books の中の /northwind-developers/）
export const BASE = '/northwind-developers/';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** コメントの1行（`code` とリンクだけ）を HTML にする。中身はクエストの Markdown なので信頼できる */
export function inline(text: string): string {
  const keep: string[] = [];
  const stash = (h: string) => `\u0000${keep.push(h) - 1}\u0000`;
  let t = text.replace(/`([^`]+)`/g, (_, c) => stash(`<code>${esc(c)}</code>`));
  t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, l, u) => stash(`<a href="${esc(u)}">${esc(l)}</a>`));
  t = esc(t);
  return t.replace(/\u0000(\d+)\u0000/g, (_, i) => keep[+i]);
}

/** 検索用の文字列。Markdown の記号を少し外す */
export const plain = (s = '') => s.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[`*>|#]/g, ' ').replace(/\s+/g, ' ').trim();
