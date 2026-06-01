@echo off
echo ========================================
echo   FastAPI Todo 应用启动脚本
echo ========================================
echo.

echo [1/2] 检查依赖...
pip install -q fastapi uvicorn pydantic
if errorlevel 1 (
    echo 错误: 依赖安装失败
    pause
    exit /b 1
)
echo 依赖安装完成 ✓
echo.

echo [2/2] 启动服务器...
echo.
echo 服务器将在 http://localhost:8000 启动
echo API 文档: http://localhost:8000/docs
echo.
echo 按 Ctrl+C 停止服务器
echo.

python app.py
