import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
const html = readFileSync('dist/index.html', 'utf8');
const profile = JSON.parse(readFileSync('src/data/profile.json', 'utf8'));
const failures = [];
const archive = readFileSync('dist/publications/index.html', 'utf8');
const publications = JSON.parse(readFileSync('src/data/publications.json', 'utf8'));
const scholar = JSON.parse(readFileSync('src/data/scholar.json', 'utf8'));
if ((archive.match(/class="publication card pub-entry"/g) || []).length !== publications.length) failures.push('Publication archive count does not match its data.');
for (const record of scholar.records) {
  // Intentionally omitted from the public website at the author's request.
  if (record.title.toLowerCase() === 'learning for clinical outcome prediction from big medical data') continue;
  if (!publications.some(pub => pub.href === record.href || pub.scholarUrl === record.href)) failures.push(`Scholar record missing from archive: ${record.title}`);
}
for (const match of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
  const url = match[1].replaceAll('&amp;', '&');
  if (url.startsWith('#') || url.startsWith('/#')) {
    const id = url.split('#')[1];
    if (!html.includes(`id="${id}"`)) failures.push(`Missing anchor: ${url}`);
  } else if (url.startsWith('/') && !url.startsWith('//')) {
    const pathname = decodeURI(url.split(/[?#]/)[0]);
    const target = join('dist', pathname, pathname.endsWith('/') ? 'index.html' : '');
    if (!existsSync(target)) failures.push(`Missing local file: ${url}`);
  }
}
for (const pub of profile.publications) if (!html.includes(pub.href)) failures.push(`Missing publication: ${pub.title}`);
if ((html.match(/class="publication card pub-entry"/g) || []).length !== profile.publications.length || profile.news.length !== 3 || profile.projects.length !== 2 || profile.education.length !== 4) failures.push('Content migration counts differ from the source.');
if (/SMILE Lab|Junzhou Huang home|uta-smile.github.io/.test(html)) failures.push('Reference lab branding remains.');
if (failures.length) { console.error(failures.join('\n')); process.exit(1); }
console.log('Verified homepage assets, internal links, anchors, content counts, and personal branding.');
