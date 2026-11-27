// Copy .jsx files to dist after build
import { copyFileSync, mkdirSync, readdirSync, statSync } from 'fs';
import { join, dirname } from 'path';

const dirs = ['components', 'pages'];

dirs.forEach(dir => {
  const srcDir = join(process.cwd(), dir);
  const destDir = join(process.cwd(), 'dist', dir);
  
  mkdirSync(destDir, { recursive: true });
  
  const files = readdirSync(srcDir);
  files.forEach(file => {
    const srcPath = join(srcDir, file);
    const destPath = join(destDir, file);
    
    if (statSync(srcPath).isFile() && file.endsWith('.jsx')) {
      copyFileSync(srcPath, destPath);
      console.log(`✅ Copied ${dir}/${file}`);
    }
  });
});

console.log('✅ All .jsx files copied to dist/');
