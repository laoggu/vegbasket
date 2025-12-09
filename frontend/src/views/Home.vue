<template>
  <div class="home">
    <div class="hero">
      <h1>欢迎使用测试系统</h1>
      <p class="subtitle">基于 gRPC、GraphQL 和 Vue.js 构建的现代化测试平台</p>
    </div>
    
    <div class="features">
      <div class="feature-card">
        <div class="feature-icon">🚀</div>
        <h3>gRPC API</h3>
        <p>高性能的RPC服务，支持多种编程语言</p>
        <p class="info">端口: 50051</p>
      </div>
      
      <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <h3>GraphQL API</h3>
        <p>灵活的查询语言，按需获取数据</p>
        <p class="info">端口: 5000</p>
      </div>
      
      <div class="feature-card">
        <div class="feature-icon">💾</div>
        <h3>MySQL 数据库</h3>
        <p>可靠的关系型数据库存储</p>
        <p class="info">支持事务和复杂查询</p>
      </div>
      
      <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <h3>Vue.js 前端</h3>
        <p>现代化的响应式用户界面</p>
        <p class="info">组件化开发</p>
      </div>
    </div>
    
    <div class="quick-links">
      <h2>快速开始</h2>
      <div class="links">
        <router-link to="/users" class="link-card">
          <h3>用户管理</h3>
          <p>查看和管理系统用户</p>
        </router-link>
        <router-link to="/graphql" class="link-card">
          <h3>GraphQL查询</h3>
          <p>使用GraphQL查询数据</p>
        </router-link>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home'
}
</script>

<style scoped>
.home {
  padding: 2rem 0;
}

.hero {
  text-align: center;
  padding: 3rem 0;
  background: white;
  border-radius: 10px;
  margin-bottom: 2rem;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.hero h1 {
  font-size: 2.5rem;
  color: #333;
  margin-bottom: 1rem;
}

.subtitle {
  font-size: 1.2rem;
  color: #666;
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}

.feature-card {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  text-align: center;
  transition: transform 0.3s;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.feature-card h3 {
  color: #667eea;
  margin-bottom: 1rem;
}

.feature-card p {
  color: #666;
  line-height: 1.6;
}

.info {
  margin-top: 0.5rem;
  font-size: 0.9rem;
  color: #999;
}

.quick-links {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.quick-links h2 {
  margin-bottom: 1.5rem;
  color: #333;
}

.links {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.link-card {
  display: block;
  padding: 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 8px;
  text-decoration: none;
  transition: transform 0.3s;
}

.link-card:hover {
  transform: scale(1.05);
}

.link-card h3 {
  margin-bottom: 0.5rem;
}

.link-card p {
  opacity: 0.9;
}
</style>


