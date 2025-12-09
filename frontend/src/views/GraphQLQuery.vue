<template>
  <div class="graphql-query">
    <h1>GraphQL 查询界面</h1>

    <!-- 编辑器 -->
    <div class="editor-panel">
      <textarea
          v-model="query"
          class="query-editor"
          placeholder="输入GraphQL查询..."
      ></textarea>
      <div class="editor-actions">
        <button @click="executeQuery" class="btn-execute">执行</button>
        <button @click="clearQuery" class="btn-clear">清空</button>
        <button @click="copyResult" class="btn-copy">复制结果</button>
      </div>
    </div>

    <!-- 结果 -->
    <div class="result-panel">
      <div v-if="loading" class="loading">执行中...</div>
      <div v-else-if="error" class="error">
        <strong>错误:</strong>
        <pre>{{ error }}</pre>
      </div>
      <div v-else-if="result" class="result">
        <pre>{{ formattedResult }}</pre>
      </div>
      <div v-else class="placeholder">查询结果将显示在这里</div>
    </div>

    <!-- 示例卡片 -->
    <div class="examples">
      <h2>一键示例</h2>
      <div class="example-cards">
        <div
            class="example-card"
            @click="loadExample('listEnterprise')"
        >
          <h3>企业列表（含车辆）</h3>
          <pre>{{ examples.listEnterprise }}</pre>
        </div>
        <div
            class="example-card"
            @click="loadExample('singleEnterprise')"
        >
          <h3>单条企业详情</h3>
          <pre>{{ examples.singleEnterprise }}</pre>
        </div>
        <div
            class="example-card"
            @click="loadExample('createEnterprise')"
        >
          <h3>新增企业</h3>
          <pre>{{ examples.createEnterprise }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { GraphQLClient } from 'graphql-request'

const client = new GraphQLClient('/graphql')

/* ---------- 示例集合 ---------- */
const examples = ref({
  listEnterprise: `{
  SurveyEnterprise(limit: 2) {
    survey_id
    enterprise_name
  }
}`,
  singleEnterprise: `query SingleEnterprise {
  SurveyEnterpriseById(id: 6) {
    survey_id
    enterprise_name
    contact_name
    contact_mobile
    revenue_2025
    vehicle_plan_3y
    customer_type
    difficulty_json
    suggestion
  }
}`,
  createEnterprise: `mutation CreateEnterprise {
  createSurveyEnterprise(data: {
    enterprise_name: "测试企业"
    contact_name: "张三"
    contact_mobile: "13800138000"
    revenue_2025: 500000
    vehicle_plan_3y: 3
    customer_type: [1, 2]
    difficulty_json: [1, 3, 5]
    suggestion: "希望增加充电桩"
  }) {
    survey_id
    enterprise_name
  }
}`
})

/* ---------- 状态 ---------- */
const query = ref(examples.value.listEnterprise)
const result = ref(null)
const error = ref('')
const loading = ref(false)

const formattedResult = computed(() =>
    JSON.stringify(result.value, null, 2)
)

/* ---------- 核心函数 ---------- */
async function executeQuery() {
  if (!query.value.trim()) return
  loading.value = true
  error.value = ''
  result.value = null
  try {
    const data = await client.request(query.value)
    result.value = data
  } catch (e) {
    error.value = e.response?.errors?.[0]?.message || e.message
  } finally {
    loading.value = false
  }
}

function loadExample(type) {
  query.value = examples.value[type] || ''
}

function clearQuery() {
  query.value = ''
  result.value = null
  error.value = ''
}

function copyResult() {
  if (!result.value) return
  navigator.clipboard.writeText(formattedResult.value)
      .then(() => alert('已复制到剪贴板'))
      .catch(() => alert('复制失败'))
}

/* ---------- 默认加载列表 ---------- */
executeQuery()
</script>

<style scoped>
.graphql-query {
  padding: 2rem;
  max-width: 1200px;
  margin: auto;
}
h1 {
  margin-bottom: 1.5rem;
  color: #333;
}
.editor-panel,
.result-panel {
  background: #fff;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}
.query-editor {
  width: 100%;
  min-height: 200px;
  padding: 1rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-family: 'Courier New', monospace;
  font-size: 0.95rem;
  resize: vertical;
}
.editor-actions {
  margin-top: 1rem;
  display: flex;
  gap: 0.75rem;
}
button {
  padding: 0.6rem 1.2rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.95rem;
}
.btn-execute {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}
.btn-clear {
  background: #f0f0f0;
  color: #666;
}
.btn-copy {
  background: #2196f3;
  color: #fff;
}
.loading,
.error,
.result,
.placeholder {
  min-height: 200px;
  padding: 1rem;
  border: 1px solid #e0e0e0;
  border-radius: 4px;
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
.result {
  background: #f8f9fa;
}
.placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #999;
}
.examples h2 {
  margin-bottom: 1rem;
  color: #333;
}
.example-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax 300px, 1fr);
  gap: 1rem;
}
.example-card {
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.2s;
}
.example-card:hover {
  border-color: #667eea;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
  transform: translateY(-2px);
}
.example-card h3 {
  margin: 0 0 0.5rem;
  color: #667eea;
  font-size: 1rem;
}
.example-card pre {
  margin: 0;
  font-size: 0.8rem;
  white-space: pre-wrap;
  word-break: break-all;
}
</style>