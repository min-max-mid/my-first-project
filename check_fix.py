"""
快速验证脚本 - 检查应用是否正常显示HTML页面
"""
import requests

def check_app():
    print("🔍 检查FastAPI Todo应用状态...\n")
    
    try:
        # 检查根路由
        response = requests.get("http://localhost:8000/")
        
        print(f"状态码: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type', 'N/A')}")
        print()
        
        # 检查返回内容类型
        content_type = response.headers.get('content-type', '')
        
        if 'text/html' in content_type:
            print("✅ 成功！返回的是HTML页面")
            print()
            print("现在可以在浏览器中访问: http://localhost:8000")
            print("你应该能看到漂亮的Todo应用界面！")
            return True
            
        elif 'application/json' in content_type:
            print("❌ 问题：返回的是JSON而不是HTML")
            print()
            print("返回的内容:")
            print(response.text)
            print()
            print("请重启服务器并刷新浏览器页面")
            return False
            
        else:
            print(f"⚠️  未知内容类型: {content_type}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ 错误：无法连接到服务器")
        print()
        print("请先启动服务器:")
        print("  python app.py")
        return False
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == "__main__":
    check_app()
