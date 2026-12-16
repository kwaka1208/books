import { defineCollection } from 'astro:content';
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
};
