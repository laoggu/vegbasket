import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 8081,
    open: true,
    proxy: {
      '/graphql': {
        target: 'http://localhost:5000',
        changeOrigin: true,
        rewrite: path => path   // 可选：保持原路径
      }
    }
  }
})