# FastAPI 前后端分离 Todo 应用
## 这行是新增的：2026-06-01 第一次从本地更新到 GitHub
这是一个使用 FastAPI 构建的简单待办事项管理应用，展示了前后端分离的架构。

## 项目结构

```
python1/
├── app.py              # FastAPI 后端主程序
├── index.html          # 前端 HTML 页面
├── static/             # 静态资源目录
│   ├── style.css       # CSS 样式文件
│   └── app.js          # JavaScript 交互逻辑
└── README.md           # 说明文档
```

## 功能特性

- ✅ 创建待办事项
- ✅ 查看所有待办事项
- ✅ 标记待办事项为已完成
- ✅ 删除待办事项
- ✅ 响应式设计，支持移动端
- ✅ 实时数据更新
- ✅ 友好的用户界面和通知提示

## 技术栈

**后端:**
- FastAPI - 高性能 Python Web 框架
- Pydantic - 数据验证
- Uvicorn - ASGI 服务器

**前端:**
- HTML5
- CSS3 (渐变、动画、响应式设计)
- Vanilla JavaScript (Fetch API)

## 安装依赖

```bash
pip install fastapi uvicorn
```

## 运行应用

1. 启动后端服务器：

```bash
python app.py
```

2. 打开浏览器访问：

```
http://localhost:8000
```

3. 你也可以访问 API 文档：

```
http://localhost:8000/docs
```

## API 接口

### 获取所有待办事项
```
GET /api/todos
```

### 获取单个待办事项
```
GET /api/todos/{id}
```

### 创建待办事项
```
POST /api/todos
Body: {
  "title": "待办事项标题",
  "description": "描述（可选）"
}
```

### 更新待办事项
```
PUT /api/todos/{id}
Body: {
  "title": "新标题",
  "description": "新描述",
  "completed": true/false
}
```

### 删除待办事项
```
DELETE /api/todos/{id}
```

### 标记为已完成
```
PATCH /api/todos/{id}/complete
```

## 特点说明

1. **前后端分离**: 前端通过 RESTful API 与后端通信
2. **CORS 支持**: 允许跨域请求，方便开发调试
3. **内存存储**: 使用字典模拟数据库，重启后数据会丢失（适合演示）
4. **自动文档**: FastAPI 自动生成 Swagger UI 文档
5. **美观界面**: 现代化渐变色设计，流畅的动画效果

## 注意事项

- 本应用使用内存存储，数据在服务器重启后会丢失
- 生产环境建议使用真正的数据库（如 PostgreSQL、MySQL 等）
- CORS 配置中的 `allow_origins=["*"]` 仅用于开发环境，生产环境应指定具体域名

## 扩展建议

- 添加数据库支持（SQLAlchemy + SQLite/PostgreSQL）
- 添加用户认证系统
- 添加待办事项分类/标签功能
- 添加搜索和过滤功能
- 添加数据持久化
