import type { ImageMetadata } from 'astro';

// src/assets/covers/<本のスラッグ>.png を読み込む
const files = import.meta.glob<{ default: ImageMetadata }>('../assets/covers/*.png', { eager: true });

export function getCover(file: string | null): ImageMetadata | undefined {
  if (!file) return undefined;
  return files[`../assets/covers/${file}`]?.default;
}
