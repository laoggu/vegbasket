# 菜篮子工程车 GraphQL API 文档  
（自动生成版本，字段与数据库 100% 对齐）

---

## 一、通用说明
- **入口**：`http://localhost:5000/graphql`  
- **请求方法**：`POST`  
- **请求头**：  
  ```
  Content-Type: application/json
  ```
- **响应**：标准 GraphQL JSON（`data`/`errors`）

---

## 二、全局标量
| 标量 | 说明 |
| --- | --- |
| `Int` / `BigInt` | 整数，BigInt 用于大数或金额（分） |
| `Float` | 小数 |
| `String` | 字符串，日期时间统一用 String |
| `[Int!]` | JSON 数组（如困难类型、客户类型） |

---

## 三、查询（Query）

### 1. 列表 + 分页 + 模糊搜索
**模板**：所有表均提供  
```graphql
{
  SurveyEnterprise(limit: 20, offset: 0, search: "清美") {
    survey_id
    enterprise_name
    revenue_2025          # 如已从黑名单移除
    contact_name
    vehicle_plan_3y
  }
}
```
- `limit`：页大小（默认 10）  
- `offset`：偏移（默认 0）  
- `search`：对 **主键 id** 或 **企业名称** 模糊匹配（生成器已自动选最优列）

### 2. 单条查询
```graphql
{
  SurveyEnterpriseById(id: 1) {
    survey_id
    enterprise_name
    submit_time
    suggestion
  }
}
```

### 3. 字典下拉
```graphql
{
  dictByType(dictType: "vehicle_type") {
    item_code
    item_name
  }
}
```

### 4. 空间圈选（5 km）
```graphql
{
  routeWithin5km(lat: 31.2304, lon: 121.4737) {
    id
    address
    arrive_time
    geom
  }
}
```

---

## 四、变更（Mutation）

### 1. 新增企业问卷
```graphql
mutation {
  createSurveyEnterprise(data: {
    enterprise_name: "测试企业"
    contact_name: "张三"
    contact_mobile: "13800138000"
    revenue_2025: 500000      # 单位：元
    vehicle_plan_3y: 3
    customer_type: [1, 2]     # 1=电商 2=连锁商超
    difficulty_json: [1, 3, 5]
    suggestion: "希望增加充电桩"
  }) {
    survey_id
    enterprise_name
  }
}
```

### 2. 修改
```graphql
mutation {
  updateSurveyEnterprise(
    id: 1
    data: { vehicle_plan_3y: 5, suggestion: "已解决" }
  ) {
    survey_id
    vehicle_plan_3y
  }
}
```

### 3. 删除
```graphql
mutation {
  deleteSurveyEnterprise(id: 1)
}
```

> 其余表（车辆、运输、合规、维保等）**完全同模板**，只需替换表名。

---

## 五、主要类型片段

### SurveyEnterprise
```graphql
type SurveyEnterprise {
  survey_id: BigInt
  enterprise_name: String
  submit_time: String
  ip: String
  contact_name: String
  contact_mobile: String     # 如已从黑名单移除
  main_business: String
  revenue_2025: BigInt       # 如已从黑名单移除
  vehicle_plan_3y: Int
  customer_type: [Int!]
  difficulty_json: [Int!]
  suggestion: String
  create_time: String
}
```

### SurveyVehicle
```graphql
type SurveyVehicle {
  id: BigInt
  survey_id: BigInt
  plate_no: String
  vehicle_type: Int          # 1=普通 2=冷藏
  plate_color: Int           # 1=蓝牌 2=黄牌
  emission_std: String
  monthly_trips: Int
  monthly_km: Int
  monthly_ton: String
  monthly_fee: BigInt        # 单位：元
  daily_nodes: Int
  peak_add_trips: Int
}
```

---

## 六、HTTP 调用示例

```bash
curl -X POST http://localhost:5000/graphql \
-H "Content-Type: application/json" \
-d @- <<EOF
{
  "query": "{ SurveyEnterprise(limit: 2) { survey_id enterprise_name } }"
}
EOF
```

---

## 七、后续扩展

1. **放开敏感字段**：从 `BLACK_FIELD` 移除后重新生成。  
2. **企业名称优先模糊**：生成器已优先用 `enterprise_name.contains(search)`，无需改代码。  
3. **关联查询**：在 resolver 里手动 `join` 或使用 `dataloaders` 即可。  
4. **生产部署**：  
   - 关闭 `debug=True`  
   - 用 `gunicorn -w 4 -b 0.0.0.0:5000 "backend.main:app"`  
   - 前端统一走 `/graphql` 单入口。

---

**文档完**