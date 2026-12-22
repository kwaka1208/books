import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';
import { topicSchema } from 'starlight-sidebar-topics/schema';

export const collections = {
  docs: defineCollection({
    loader: docsLoader(),
    schema: docsSchema({
      extend: topicSchema.extend({
        /**
         * 章見出しのページにする（くわしくは src/utils/chapters.ts）
         * サイドバーでは、このページのあとに並ぶページを、次の章見出しまでまとめて折りたためるようにする
         */
        chapterHeading: z.boolean().optional(),
      }),
    }),
  }),

  // Northwind Developers（Rookie Quest に出てくるサイト。src/pages/northwind-developers/）
  // 中身は rookie-quest の build_site.py --books が src/content/northwind/ に書き出す（直接編集しない）
  // Northwind Answers：質問1つがフォルダ。0.md が質問、closed.md が閉じた理由、1.md… が回答（クエストの Markdown の順）
  nwForum: defineCollection({
    loader: glob({ pattern: '**/*.md', base: './src/content/northwind/forum' }),
    schema: z.object({
      kind: z.enum(['question', 'answer', 'closed']),
      qid: z.string(),
      order: z.number(),
      title: z.string().optional(),
      user: z.string().optional(),
      score: z.number().default(0),
      tags: z.array(z.string()).default([]),
      accepted: z.boolean().default(false),
      year: z.string().default(''),
      comments: z.array(z.object({ user: z.string(), year: z.string(), text: z.string() })).default([]),
    }),
  }),
  // ライブラリのドキュメント（phonebook、kitchen）
  nwLibdocs: defineCollection({
    loader: glob({ pattern: '**/*.md', base: './src/content/northwind/libdocs' }),
    schema: z.object({ lib: z.string(), title: z.string() }),
  }),
};
