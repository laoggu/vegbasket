import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(router)
app.mount('#app')

// Vite HMR 保险代码（可选）
if (import.meta.hot) {
  import.meta.hot.accept()
}