// API基础URL
const API_BASE_URL = 'http://localhost:8000/api';

// DOM元素
const todoForm = document.getElementById('todoForm');
const todoTitleInput = document.getElementById('todoTitle');
const todoDescriptionInput = document.getElementById('todoDescription');
const todoList = document.getElementById('todoList');
const todoCount = document.getElementById('todoCount');
const emptyState = document.getElementById('emptyState');

// 加载所有待办事项
async function loadTodos() {
    try {
        const response = await fetch(`${API_BASE_URL}/todos`);
        if (!response.ok) {
            throw new Error('Failed to fetch todos');
        }
        const todos = await response.json();
        renderTodos(todos);
    } catch (error) {
        console.error('Error loading todos:', error);
        showNotification('加载待办事项失败', 'error');
    }
}

// 渲染待办事项列表
function renderTodos(todos) {
    todoList.innerHTML = '';
    todoCount.textContent = todos.length;
    
    if (todos.length === 0) {
        emptyState.style.display = 'block';
        return;
    }
    
    emptyState.style.display = 'none';
    
    // 按创建时间倒序排列
    todos.sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
    
    todos.forEach(todo => {
        const todoElement = createTodoElement(todo);
        todoList.appendChild(todoElement);
    });
}

// 创建待办事项DOM元素
function createTodoElement(todo) {
    const div = document.createElement('div');
    div.className = `todo-item ${todo.completed ? 'completed' : ''}`;
    div.dataset.id = todo.id;
    
    const createdAt = new Date(todo.created_at).toLocaleString('zh-CN');
    
    div.innerHTML = `
        <div class="todo-header">
            <div class="todo-title">${escapeHtml(todo.title)}</div>
            <div class="todo-actions">
                ${!todo.completed ? `<button class="btn btn-complete" onclick="completeTodo(${todo.id})">✓ 完成</button>` : ''}
                <button class="btn btn-delete" onclick="deleteTodo(${todo.id})">🗑 删除</button>
            </div>
        </div>
        ${todo.description ? `<div class="todo-description">${escapeHtml(todo.description)}</div>` : ''}
        <div class="todo-meta">
            <span>创建于: ${createdAt}</span>
            <span>${todo.completed ? '✅ 已完成' : '⏳ 进行中'}</span>
        </div>
    `;
    
    return div;
}

// 添加新待办事项
todoForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const title = todoTitleInput.value.trim();
    const description = todoDescriptionInput.value.trim();
    
    if (!title) {
        showNotification('请输入待办事项标题', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ title, description })
        });
        
        if (!response.ok) {
            throw new Error('Failed to create todo');
        }
        
        const newTodo = await response.json();
        showNotification('待办事项添加成功！', 'success');
        
        // 清空表单
        todoTitleInput.value = '';
        todoDescriptionInput.value = '';
        
        // 重新加载列表
        await loadTodos();
        
    } catch (error) {
        console.error('Error creating todo:', error);
        showNotification('添加待办事项失败', 'error');
    }
});

// 标记待办事项为已完成
async function completeTodo(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}/complete`, {
            method: 'PATCH'
        });
        
        if (!response.ok) {
            throw new Error('Failed to complete todo');
        }
        
        showNotification('待办事项已标记为完成', 'success');
        await loadTodos();
        
    } catch (error) {
        console.error('Error completing todo:', error);
        showNotification('操作失败', 'error');
    }
}

// 删除待办事项
async function deleteTodo(id) {
    if (!confirm('确定要删除这个待办事项吗？')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'DELETE'
        });
        
        if (!response.ok) {
            throw new Error('Failed to delete todo');
        }
        
        showNotification('待办事项已删除', 'success');
        await loadTodos();
        
    } catch (error) {
        console.error('Error deleting todo:', error);
        showNotification('删除失败', 'error');
    }
}

// HTML转义函数，防止XSS攻击
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// 显示通知消息
function showNotification(message, type = 'info') {
    // 创建通知元素
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // 添加样式
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '15px 25px',
        borderRadius: '8px',
        color: 'white',
        fontSize: '1em',
        zIndex: '1000',
        animation: 'slideInRight 0.3s ease-out',
        boxShadow: '0 5px 15px rgba(0,0,0,0.2)'
    });
    
    // 根据类型设置背景色
    if (type === 'success') {
        notification.style.background = 'linear-gradient(135deg, #28a745 0%, #20c997 100%)';
    } else if (type === 'error') {
        notification.style.background = 'linear-gradient(135deg, #dc3545 0%, #ff6b6b 100%)';
    } else {
        notification.style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
    }
    
    document.body.appendChild(notification);
    
    // 3秒后自动移除
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// 添加CSS动画
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// 页面加载时获取待办事项
document.addEventListener('DOMContentLoaded', loadTodos);
