// vite.config.js
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'url'

export default defineConfig({
    plugins: [vue()],
    root: fileURLToPath(new URL('.', import.meta.url)),
    publicDir: 'public',
    server: {
        port: 8081,
        open: true,
        proxy: {
            '/graphql': {
                target: 'http://localhost:5000',
                changeOrigin: true
            }
        }
    },
    resolve: {
        alias: {
            '@': fileURLToPath(new URL('./src', import.meta.url))
        }
    }
})