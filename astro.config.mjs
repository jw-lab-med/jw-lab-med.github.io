import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readdirSync } from 'node:fs';
const site = 'https://jw-lab-med.github.io';
const archivedPages = readdirSync('public', { recursive: true }).map(String)
  .map(path => path.replaceAll('\\', '/')).filter(path => path.endsWith('/index.html'))
  .map(path => `${site}/${path.slice(0, -10)}`);
export default defineConfig({ site, output: 'static', devToolbar: { enabled: false }, integrations: [sitemap({ customPages: archivedPages })] });
