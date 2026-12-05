import { defineConfig } from 'vite';
import tailwind from '@tailwindcss/vite';
import { fileURLToPath } from 'node:url';
export default defineConfig({base:'./',plugins:[tailwind()],resolve:{alias:{'@':fileURLToPath(new URL('./app',import.meta.url))}},build:{outDir:'src'}});
