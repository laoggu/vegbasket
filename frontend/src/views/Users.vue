<template>
  <div class="users">
    <div class="header">
      <h1>用户管理</h1>
      <button @click="showCreateModal = true" class="btn-primary">创建用户</button>
    </div>
    
    <div class="user-list">
      <div v-if="loading" class="loading">加载中...</div>
      <div v-else-if="users.length === 0" class="empty">暂无用户数据</div>
      <div v-else class="user-cards">
        <div v-for="user in users" :key="user.id" class="user-card">
          <div class="user-info">
            <h3>{{ user.full_name || user.username }}</h3>
            <p class="username">@{{ user.username }}</p>
            <p class="email">{{ user.email }}</p>
            <p class="status" :class="{ active: user.is_active }">
              {{ user.is_active ? '活跃' : '禁用' }}
            </p>
          </div>
          <div class="user-actions">
            <button @click="editUser(user)" class="btn-edit">编辑</button>
            <button @click="deleteUser(user.id)" class="btn-delete">删除</button>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 创建/编辑用户模态框 -->
    <div v-if="showCreateModal || showEditModal" class="modal-overlay" @click="closeModal">
      <div class="modal" @click.stop>
        <h2>{{ showCreateModal ? '创建用户' : '编辑用户' }}</h2>
        <form @submit.prevent="submitForm">
          <div class="form-group">
            <label>用户名</label>
            <input v-model="form.username" type="text" required />
          </div>
          <div class="form-group">
            <label>邮箱</label>
            <input v-model="form.email" type="email" required />
          </div>
          <div class="form-group">
            <label>全名</label>
            <input v-model="form.full_name" type="text" />
          </div>
          <div v-if="showEditModal" class="form-group">
            <label>
              <input v-model="form.is_active" type="checkbox" />
              激活状态
            </label>
          </div>
          <div class="form-actions">
            <button type="button" @click="closeModal" class="btn-cancel">取消</button>
            <button type="submit" class="btn-submit">提交</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { GraphQLClient } from 'graphql-request'

const graphqlClient = new GraphQLClient('http://localhost:5000/graphql')

const GET_USERS_QUERY = `
  query {
    users {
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
  }
`

const CREATE_USER_MUTATION = `
  mutation CreateUser($input: CreateUserInput!) {
    createUser(input: $input) {
      user {
        id
        username
        email
        fullName
        isActive
      }
      success
      message
    }
  }
`

const UPDATE_USER_MUTATION = `
  mutation UpdateUser($id: Int!, $input: UpdateUserInput!) {
    updateUser(id: $id, input: $input) {
      user {
        id
        username
        email
        fullName
        isActive
      }
      success
      message
    }
  }
`

const DELETE_USER_MUTATION = `
  mutation DeleteUser($id: Int!) {
    deleteUser(id: $id) {
      success
      message
    }
  }
`

export default {
  name: 'Users',
  data() {
    return {
      users: [],
      loading: false,
      showCreateModal: false,
      showEditModal: false,
      form: {
        username: '',
        email: '',
        full_name: '',
        is_active: true
      },
      editingUserId: null
    }
  },
  mounted() {
    this.fetchUsers()
  },
  methods: {
    async fetchUsers() {
      this.loading = true
      try {
        const data = await graphqlClient.request(GET_USERS_QUERY)
        // 返回字段统一驼峰
        this.users = data.users.edges.map(e => ({
          id: e.node.id,
          username: e.node.username,
          email: e.node.email,
          fullName: e.node.fullName,   // ✅ 驼峰
          isActive: e.node.isActive    // ✅ 驼峰
        }))
      } catch (error) {
        console.error('获取用户失败:', error)
        alert('获取用户列表失败: ' + error.message)
      } finally {
        this.loading = false
      }
    },
    async submitForm() {
      try {
        if (this.showCreateModal) {
          const data = await graphqlClient.request(CREATE_USER_MUTATION, {
          input: {
              username: this.form.username,
              email: this.form.email,
              fullName: this.form.fullName,  // ✅
              isActive: this.form.isActive   // ✅
            }
          })
          if (data.createUser.success) {
            alert('用户创建成功')
            this.closeModal()
            this.fetchUsers()
          } else {
            alert('创建失败: ' + data.createUser.message)
          }
        } else {
          const data = await graphqlClient.request(UPDATE_USER_MUTATION, {
            id: this.editingUserId,
            input: {
              username: this.form.username,
              email: this.form.email,
              full_name: this.form.full_name,
              is_active: this.form.is_active
            }
          })
          if (data.updateUser.success) {
            alert('用户更新成功')
            this.closeModal()
            this.fetchUsers()
          } else {
            alert('更新失败: ' + data.updateUser.message)
          }
        }
      } catch (error) {
        console.error('操作失败:', error)
        alert('操作失败: ' + error.message)
      }
    },
    editUser(user) {
      this.editingUserId = user.id
      this.form = {
        username: user.username,
        email: user.email,
        full_name: user.full_name,
        is_active: user.is_active
      }
      this.showEditModal = true
    },
    async deleteUser(userId) {
      if (!confirm('确定要删除这个用户吗？')) {
        return
      }
      try {
        const data = await graphqlClient.request(DELETE_USER_MUTATION, {
          id: userId
        })
        if (data.deleteUser.success) {
          alert('用户删除成功')
          this.fetchUsers()
        } else {
          alert('删除失败: ' + data.deleteUser.message)
        }
      } catch (error) {
        console.error('删除失败:', error)
        alert('删除失败: ' + error.message)
      }
    },
    closeModal() {
      this.showCreateModal = false
      this.showEditModal = false
      this.form = {
        username: '',
        email: '',
        full_name: '',
        is_active: true
      }
      this.editingUserId = null
    }
  }
}
</script>

<style scoped>
.users {
  padding: 2rem 0;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  background: white;
  padding: 1.5rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.header h1 {
  color: #333;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 5px;
  cursor: pointer;
  font-size: 1rem;
  transition: transform 0.2s;
}

.btn-primary:hover {
  transform: scale(1.05);
}

.user-list {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.loading, .empty {
  text-align: center;
  padding: 3rem;
  color: #999;
}

.user-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.user-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 1.5rem;
  transition: box-shadow 0.3s;
}

.user-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.user-info h3 {
  color: #333;
  margin-bottom: 0.5rem;
}

.username {
  color: #667eea;
  font-weight: 500;
  margin-bottom: 0.5rem;
}

.email {
  color: #666;
  margin-bottom: 0.5rem;
}

.status {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.85rem;
  background: #f0f0f0;
  color: #999;
}

.status.active {
  background: #e8f5e9;
  color: #4caf50;
}

.user-actions {
  margin-top: 1rem;
  display: flex;
  gap: 0.5rem;
}

.btn-edit, .btn-delete {
  flex: 1;
  padding: 0.5rem;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-edit {
  background: #2196f3;
  color: white;
}

.btn-delete {
  background: #f44336;
  color: white;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  width: 90%;
  max-width: 500px;
}

.modal h2 {
  margin-bottom: 1.5rem;
  color: #333;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #666;
  font-weight: 500;
}

.form-group input[type="text"],
.form-group input[type="email"] {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 1rem;
}

.form-group input[type="checkbox"] {
  margin-right: 0.5rem;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
}

.btn-cancel, .btn-submit {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 1rem;
}

.btn-cancel {
  background: #f0f0f0;
  color: #666;
}

.btn-submit {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}
</style>


