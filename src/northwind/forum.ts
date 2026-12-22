import { getCollection, type CollectionEntry } from 'astro:content';
export type Post = CollectionEntry<'nwForum'>;

/** 質問ごとに、質問・閉じた理由・回答（クエストの Markdown の順。並べ替えない）をまとめる */
export async function questions() {
  const all = await getCollection('nwForum');
  const byQ = new Map<string, Post[]>();
  for (const p of all) byQ.set(p.data.qid, [...(byQ.get(p.data.qid) ?? []), p]);
  return [...byQ.entries()]
    .map(([qid, posts]) => ({
      qid,
      question: posts.find((p) => p.data.kind === 'question')!,
      closed: posts.find((p) => p.data.kind === 'closed'),
      answers: posts.filter((p) => p.data.kind === 'answer').sort((a, b) => a.data.order - b.data.order),
    }))
    .sort((a, b) => (a.qid < b.qid ? 1 : -1)); // 新しい質問（番号の大きいもの）から
}
