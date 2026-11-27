import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: './index.html',
      },
    },
  },
  publicDir: 'public',
  server: {
    port: 3000,
  },
  // Copy .jsx files to dist for direct loading
  assetsInclude: ['**/*.jsx'],
})
