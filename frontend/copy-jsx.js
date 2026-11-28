// Copy runtime-loaded source files (JSX pages/components, JS hooks, static assets) to dist after `vite build`.
// index.html loads these files at runtime via fetch + @babel/standalone, so they must exist as-is in dist/.
import { copyFileSync, existsSync, mkdirSync, readdirSync, statSync } from 'fs';
import { join } from 'path';

const targets = [
  { dir: 'components', exts: ['.jsx', '.js'] },
  { dir: 'pages', exts: ['.jsx', '.js'] },
  { dir: 'hooks', exts: ['.js', '.jsx'] },
  { dir: 'assets', exts: null }, // copy every static asset (logo, favicons)
];

let copied = 0;
for (const { dir, exts } of targets) {
  const srcDir = join(process.cwd(), dir);
  if (!existsSync(srcDir)) {
    console.warn(`⚠️ Skip missing folder: ${dir}/`);
    continue;
  }
  const destDir = join(process.cwd(), 'dist', dir);
  mkdirSync(destDir, { recursive: true });
  for (const file of readdirSync(srcDir)) {
    const srcPath = join(srcDir, file);
    if (!statSync(srcPath).isFile()) continue;
    if (exts && !exts.some((ext) => file.endsWith(ext))) continue;
    copyFileSync(srcPath, join(destDir, file));
    copied += 1;
    console.log(`✅ Copied ${dir}/${file}`);
  }
}

console.log(`✅ Copied ${copied} runtime files to dist/`);
