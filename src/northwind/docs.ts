import type { CollectionEntry } from 'astro:content';
/** phonebook/index.md → phonebook、phonebook/v2/api.md → phonebook/v2/api */
export const route = (d: CollectionEntry<'nwLibdocs'>) =>
  d.filePath!.replace(/^.*\/northwind\/libdocs\//, '').replace(/(\/index)?\.md$/, '');
