<template>
  <div class="graphql-query">
    <h1>GraphQL 查询界面</h1>
    
    <div class="query-container">
      <div class="query-panel">
        <h2>查询编辑器</h2>
        <textarea 
          v-model="query" 
          class="query-editor"
          placeholder="输入GraphQL查询..."
        ></textarea>
        <div class="query-actions">
          <button @click="executeQuery" class="btn-execute">执行查询</button>
          <button @click="loadExample" class="btn-example">加载示例</button>
          <button @click="clearQuery" class="btn-clear">清空</button>
        </div>
      </div>
      
      <div class="result-panel">
        <h2>查询结果</h2>
        <div v-if="loading" class="loading">执行中...</div>
        <div v-else-if="error" class="error">
          <strong>错误:</strong>
          <pre>{{ error }}</pre>
        </div>
        <div v-else-if="result" class="result">
          <pre>{{ formattedResult }}</pre>
        </div>
        <div v-else class="placeholder">
          查询结果将显示在这里
        </div>
      </div>
    </div>
    
    <div class="examples">
      <h2>示例查询</h2>
      <div class="example-cards">
        <div class="example-card" @click="loadExampleQuery('getUser')">
          <h3>获取单个用户</h3>
          <pre>{{ examples.getUser }}</pre>
        </div>
        <div class="example-card" @click="loadExampleQuery('listUsers')">
          <h3>列出所有用户</h3>
          <pre>{{ examples.listUsers }}</pre>
        </div>
        <div class="example-card" @click="loadExampleQuery('createUser')">
          <h3>创建用户</h3>
          <pre>{{ examples.createUser }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'
import { GraphQLClient } from 'graphql-request'

const graphqlClient = new GraphQLClient('http://localhost:5000/graphql')

const examples = ref({
  getUser: `query {
  user(id: 1) {
    id
    username
    email
    fullName
    isActive
  }
}`,
  listUsers: `query {
  users(limit: 5) {
    edges {
      node {
        id
        username
        email
        fullName
        isActive
      }
    }
  }
}`,
  createUser: `mutation {
  createUser(input: {
    username: "demo"
    email: "demo@example.com"
    fullName: "Demo User"
  }) {
    user { id username email fullName }
    success
    message
  }
}`
})

const query = ref(examples.value.listUsers)
const result = ref(null)
const error = ref(null)
const loading = ref(false)

const client = new GraphQLClient('http://localhost:5000/graphql')

const formattedResult = computed(() => JSON.stringify(result.value, null, 2))

async function executeQuery() {
  if (!query.value.trim()) return alert('请输入查询语句')
  loading.value = true
  error.value = null
  result.value = null
  try {
    const data = await client.request(query.value)
    result.value = data
  } catch (err) {
    error.value = err.response?.errors?.[0]?.message || err.message
  } finally {
    loading.value = false
  }
}

function loadExample() { query.value = examples.value.listUsers }
function loadExampleQuery(type) { query.value = examples.value[type] || '' }
function clearQuery() {
  query.value = ''
  result.value = null
  error.value = null
}
</script>


<style scoped>
.graphql-query {
  padding: 2rem 0;
}

.graphql-query > h1 {
  margin-bottom: 2rem;
  color: #333;
}

.query-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-bottom: 3rem;
}

.query-panel, .result-panel {
  background: white;
  padding: 1.5rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.query-panel h2, .result-panel h2 {
  margin-bottom: 1rem;
  color: #333;
}

.query-editor {
  width: 100%;
  min-height: 300px;
  padding: 1rem;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-family: 'Courier New', monospace;
  font-size: 0.9rem;
  resize: vertical;
  margin-bottom: 1rem;
}

.query-actions {
  display: flex;
  gap: 1rem;
}

.btn-execute, .btn-example, .btn-clear {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 1rem;
}

.btn-execute {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.btn-example {
  background: #2196f3;
  color: white;
}

.btn-clear {
  background: #f0f0f0;
  color: #666;
}

.loading, .error, .result, .placeholder {
  min-height: 300px;
  padding: 1rem;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-family: 'Courier New', monospace;
  font-size: 0.9rem;
  overflow-x: auto;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #999;
}

.error {
  background: #ffebee;
  color: #c62828;
}

.error pre {
  margin-top: 0.5rem;
  white-space: pre-wrap;
}

.result pre {
  margin: 0;
  white-space: pre-wrap;
  word-wrap: break-word;
}

.placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #999;
}

.examples {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.examples h2 {
  margin-bottom: 1.5rem;
  color: #333;
}

.example-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.example-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 1.5rem;
  cursor: pointer;
  transition: all 0.3s;
}

.example-card:hover {
  border-color: #667eea;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
  transform: translateY(-2px);
}

.example-card h3 {
  color: #667eea;
  margin-bottom: 1rem;
}

.example-card pre {
  background: #f5f5f5;
  padding: 1rem;
  border-radius: 5px;
  overflow-x: auto;
  font-size: 0.85rem;
  margin: 0;
}
</style>


