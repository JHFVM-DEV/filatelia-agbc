import type { StampItem } from '@/data/stamps';

const categoryImages: Record<string, string> = {
  'sobres-primer-dia': '/images/sobre-bolivia-navidad-2001.png',
  'hojitas-bloque': '/images/hojita-bolivia.png',
};

export function categoryCover(slug: string, stamps: StampItem[]) {
  return categoryImages[slug] ?? stamps.find(stamp => stamp.category === slug)?.front_image;
}
