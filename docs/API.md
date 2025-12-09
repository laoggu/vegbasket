下面给出**与新版目录完全一致**的 `API.md`（已去除旧目录名、补充 Ariadne 字段、统一示例），并附带「代码合规检查」清单，可直接覆盖原文件。

----------------------------------------
API.md
----------------------------------------
```markdown
# API 文档

## 概述
测试系统提供双 API：
- **gRPC API**：高性能 RPC，端口 50051
- **GraphQL API**：灵活查询，端口 5000（基于 Ariadne）

---

## gRPC API

### 服务地址
```
localhost:50051
```

### 用户服务 (UserService)

#### 1. GetUser
```protobuf
rpc GetUser (GetUserRequest) returns (UserResponse);
```
请求：
```json
{ "id": 1 }
```
响应：
```json
{
  "id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "full_name": "测试用户",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00"
}
```

#### 2. CreateUser
```protobuf
rpc CreateUser (CreateUserRequest) returns (UserResponse);
```
请求：
```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "full_name": "新用户"
}
```

#### 3. ListUsers
```protobuf
rpc ListUsers (ListUsersRequest) returns (ListUsersResponse);
```
请求：
```json
{ "page": 1, "page_size": 10 }
```
响应：
```json
{
  "users": [ /* UserResponse 数组 */ ],
  "total": 100,
  "page": 1,
  "page_size": 10
}
```

#### 4. UpdateUser
```protobuf
rpc UpdateUser (UpdateUserRequest) returns (UserResponse);
```

#### 5. DeleteUser
```protobuf
rpc DeleteUser (DeleteUserRequest) returns (DeleteUserResponse);
```

Proto 定义：`backend/proto/user.proto`  
生成代码：`backend/grpc_generated/`

---

## GraphQL API

### 端点
```
http://localhost:5000/graphql
```
内置 GraphQL Playground（GET）

### 查询（Query）
```graphql
user(id: Int!)              : User
users(limit: Int, offset: Int): [User!]!
userByUsername(username: String!) : User
```

### 变更（Mutation）
```graphql
createUser (username!, email!, fullName) : UserPayload!
updateUser (id!, username, email, fullName, isActive) : UserPayload!
deleteUser (id!) : DeletePayload!
```

### 示例

#### 查询单个用户
```graphql
query {
  user(id: 1) {
    id
    username
    email
    fullName
    isActive
    createdAt
    updatedAt
  }
}
```

#### 创建用户
```graphql
mutation {
  createUser(
    username: "alice"
    email: "alice@example.com"
    fullName: "Alice"
  ) {
    user { id username }
    success
    message
  }
}
```

#### 删除用户
```graphql
mutation {
  deleteUser(id: 1) {
    success
    message
  }
}
```

### 类型定义
```graphql
type User {
  id: Int!
  username: String!
  email: String!
  fullName: String
  isActive: Boolean!
  createdAt: String
  updatedAt: String
}

type UserPayload {
  user: User
  success: Boolean!
  message: String!
}

type DeletePayload {
  success: Boolean!
  message: String!
}
```

---

## 错误处理

### gRPC
状态码同官方定义：`NOT_FOUND` / `ALREADY_EXISTS` / `INTERNAL`

### GraphQL
标准 `errors` 数组：
```json
{
  "errors": [
    { "message": "用户不存在", "locations": ["..."], "path": ["user"] }
  ]
}
```

---

## 客户端示例

### Python gRPC
```python
import grpc, user_pb2, user_pb2_grpc

with grpc.insecure_channel('localhost:50051') as ch:
    stub = user_pb2_grpc.UserServiceStub(ch)
    print(stub.GetUser(user_pb2.GetUserRequest(id=1)))
```

### JS GraphQL
```javascript
import { GraphQLClient } from 'graphql-request'
const client = new GraphQLClient('http://localhost:5000/graphql')
const data = await client.request(`query { users(limit: 2) { id username } }`)
console.log(data)
```
```

