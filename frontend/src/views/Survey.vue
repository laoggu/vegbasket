<template>
  <div class="survey">
    <h1>菜篮子企业问卷</h1>

    <!-- 列表 + 搜索 -->
    <div class="bar">
      <input v-model="keyword" placeholder="企业名称关键字" />
      <button @click="search">搜索</button>
      <button @click="loadAll">刷新全部</button>
    </div>

    <!-- 结果 -->
    <div v-if="loading" class="loading">加载中...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="list.length">
      <div v-for="e in list" :key="e.survey_id" class="card">
        <h3>{{ e.enterprise_name }}</h3>
        <p>主营业务：{{ e.main_business }}</p>
        <p>2025营收：{{ (e.revenue_2025 / 10000).toFixed(2) }} 万元</p>
        <p>车辆计划：{{ e.vehicle_plan_3y }} 辆</p>
        <p>建议：{{ e.suggestion || '无' }}</p>
      </div>
    </div>
    <div v-else class="empty">暂无数据</div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { GraphQLClient } from 'graphql-request'

const client = new GraphQLClient('/graphql')

const keyword = ref('')
const list = ref([])
const loading = ref(false)
const error = ref('')

async function loadAll() {
  loading.value = true
  error.value = ''
  try {
    const data = await client.request(`
      query {
        SurveyEnterprise(limit: 20) {
          survey_id
          enterprise_name
          main_business
          revenue_2025
          vehicle_plan_3y
          suggestion
        }
      }
    `)
    list.value = data.SurveyEnterprise
  } catch (e) {
    error.value = e.response?.errors?.[0]?.message || e.message
  } finally {
    loading.value = false
  }
}

async function search() {
  if (!keyword.value.trim()) return loadAll()
  loading.value = true
  error.value = ''
  try {
    const data = await client.request(`
      query($kw: String!) {
        SurveyEnterprise(limit: 20, search: $kw) {
          survey_id
          enterprise_name
          main_business
          revenue_2025
          vehicle_plan_3y
          suggestion
        }
      }
    `, { kw: keyword.value })
    list.value = data.SurveyEnterprise
  } catch (e) {
    error.value = e.response?.errors?.[0]?.message || e.message
  } finally {
    loading.value = false
  }
}

loadAll()
</script>

<style scoped>
.survey {
  padding: 2rem;
  max-width: 1000px;
  margin: auto;
}
.bar {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 1.5rem;
}
.bar input {
  flex: 1;
  padding: 0.5rem 1rem;
  border: 1px solid #ccc;
  border-radius: 4px;
}
.bar button {
  padding: 0.5rem 1.5rem;
  border: none;
  border-radius: 4px;
  background: #667eea;
  color: #fff;
  cursor: pointer;
}
.loading, .error, .empty {
  text-align: center;
  padding: 2rem;
  color: #999;
}
.error {
  color: #e74c3c;
}
.card {
  background: #fff;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,.08);
}
.card h3 {
  margin: 0 0 0.5rem;
  color: #333;
}
.card p {
  margin: 0.25rem 0;
  color: #666;
}
</style>