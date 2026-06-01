from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uvicorn
import os

app = FastAPI(title="Todo API", version="1.0.0")

# 配置CORS，允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该指定具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件目录
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# 数据模型
class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool
    created_at: str
    
    class Config:
        from_attributes = True

# 模拟数据库（使用内存字典存储）
todos_db = {}
todo_id_counter = 1

# API路由
@app.get("/")
def read_root():
    """提供前端页面"""
    # 使用绝对路径确保能找到index.html
    index_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    
    if os.path.exists(index_path):
        return FileResponse(
            path=index_path,
            media_type="text/html",
            headers={"Cache-Control": "no-cache"}
        )
    
    # 如果找不到HTML文件，返回API信息
    return {
        "message": "Welcome to Todo List API",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/api/todos", response_model=List[TodoResponse])
def get_todos():
    """获取所有待办事项"""
    return list(todos_db.values())

@app.get("/api/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    """获取单个待办事项"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos_db[todo_id]

@app.post("/api/todos", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate):
    """创建新的待办事项"""
    global todo_id_counter
    new_todo = {
        "id": todo_id_counter,
        "title": todo.title,
        "description": todo.description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    todos_db[todo_id_counter] = new_todo
    todo_id_counter += 1
    return new_todo

@app.put("/api/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo_update: TodoUpdate):
    """更新待办事项"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo = todos_db[todo_id]
    update_data = todo_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        todo[key] = value
    
    todos_db[todo_id] = todo
    return todo

@app.delete("/api/todos/{todo_id}")
def delete_todo(todo_id: int):
    """删除待办事项"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    del todos_db[todo_id]
    return {"message": "Todo deleted successfully"}

@app.patch("/api/todos/{todo_id}/complete", response_model=TodoResponse)
def complete_todo(todo_id: int):
    """标记待办事项为已完成"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todos_db[todo_id]["completed"] = True
    return todos_db[todo_id]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
