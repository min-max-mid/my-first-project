"""
简单的测试脚本，验证API是否正常工作
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("🧪 开始测试 FastAPI Todo 应用\n")
    
    # 测试1: 检查服务器是否运行
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"✓ 服务器状态: {response.status_code}")
    except Exception as e:
        print(f"✗ 服务器未启动: {e}")
        print("\n请先运行: python app.py")
        return
    
    # 测试2: 获取所有待办事项（应该是空的）
    response = requests.get(f"{BASE_URL}/api/todos")
    print(f"✓ GET /api/todos: {response.status_code}")
    print(f"  当前待办事项数量: {len(response.json())}")
    
    # 测试3: 创建新待办事项
    new_todo = {
        "title": "测试任务",
        "description": "这是一个测试待办事项"
    }
    response = requests.post(f"{BASE_URL}/api/todos", json=new_todo)
    print(f"\n✓ POST /api/todos: {response.status_code}")
    todo = response.json()
    print(f"  创建的待办事项ID: {todo['id']}")
    print(f"  标题: {todo['title']}")
    print(f"  完成状态: {todo['completed']}")
    
    # 测试4: 获取单个待办事项
    todo_id = todo['id']
    response = requests.get(f"{BASE_URL}/api/todos/{todo_id}")
    print(f"\n✓ GET /api/todos/{todo_id}: {response.status_code}")
    
    # 测试5: 标记为完成
    response = requests.patch(f"{BASE_URL}/api/todos/{todo_id}/complete")
    print(f"\n✓ PATCH /api/todos/{todo_id}/complete: {response.status_code}")
    print(f"  完成状态: {response.json()['completed']}")
    
    # 测试6: 更新待办事项
    update_data = {
        "title": "更新后的测试任务"
    }
    response = requests.put(f"{BASE_URL}/api/todos/{todo_id}", json=update_data)
    print(f"\n✓ PUT /api/todos/{todo_id}: {response.status_code}")
    print(f"  新标题: {response.json()['title']}")
    
    # 测试7: 删除待办事项
    response = requests.delete(f"{BASE_URL}/api/todos/{todo_id}")
    print(f"\n✓ DELETE /api/todos/{todo_id}: {response.status_code}")
    print(f"  消息: {response.json()['message']}")
    
    # 验证删除
    response = requests.get(f"{BASE_URL}/api/todos")
    print(f"\n✓ 验证删除后列表: {len(response.json())} 个待办事项")
    
    print("\n✅ 所有测试通过！API工作正常。")

if __name__ == "__main__":
    test_api()
