#!/usr/bin/env python3
"""
Dangerous Dave Web Launcher Server
游戏网页启动服务器 - 提供网页界面并启动本地游戏
"""

import http.server
import socketserver
import subprocess
import os
import sys
import json
import webbrowser
from pathlib import Path

# 配置
PORT = 8080
GAME_DIR = Path(__file__).parent.parent  # 游戏根目录
VENV_PYTHON = GAME_DIR / ".venv" / "Scripts" / "python.exe"
GAME_SCRIPT = GAME_DIR / "main.py"


class GameHandler(http.server.SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器"""
    
    def __init__(self, *args, **kwargs):
        # 设置静态文件目录
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)
    
    def end_headers(self):
        # 添加CORS头，允许跨域请求
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_OPTIONS(self):
        # 处理预检请求
        self.send_response(200)
        self.end_headers()
    
    def do_GET(self):
        """处理GET请求"""
        if self.path == '/start-game':
            self.handle_start_game()
        elif self.path == '/':
            # 默认返回index.html
            self.path = '/index.html'
            super().do_GET()
        else:
            super().do_GET()
    
    def handle_start_game(self):
        """处理启动游戏请求"""
        try:
            success, message = start_game()
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            response = {
                'success': success,
                'message': message
            }
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            response = {
                'success': False,
                'error': str(e)
            }
            self.wfile.write(json.dumps(response).encode())
    
    def log_message(self, format, *args):
        """自定义日志输出"""
        print(f"[Web Server] {self.address_string()} - {format % args}")


def start_game():
    """
    启动游戏（隐藏终端窗口）
    返回: (success: bool, message: str)
    """
    print(f"[Game Launcher] 正在启动游戏...")
    print(f"[Game Launcher] 游戏目录: {GAME_DIR}")
    print(f"[Game Launcher] Python解释器: {VENV_PYTHON}")
    print(f"[Game Launcher] 游戏脚本: {GAME_SCRIPT}")
    
    # 检查虚拟环境Python是否存在
    if not VENV_PYTHON.exists():
        return False, f"虚拟环境Python不存在: {VENV_PYTHON}"
    
    # 检查游戏脚本是否存在
    if not GAME_SCRIPT.exists():
        return False, f"游戏脚本不存在: {GAME_SCRIPT}"
    
    try:
        # Windows特定配置：隐藏控制台窗口
        startupinfo = None
        creationflags = 0
        
        if sys.platform == 'win32':
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = 0  # SW_HIDE - 隐藏窗口
            creationflags = subprocess.CREATE_NO_WINDOW  # 不创建新窗口
        
        # 启动游戏进程
        process = subprocess.Popen(
            [str(VENV_PYTHON), str(GAME_SCRIPT)],
            cwd=str(GAME_DIR),
            startupinfo=startupinfo,
            creationflags=creationflags,
            stdout=subprocess.DEVNULL,  # 重定向输出到空设备
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL
        )
        
        print(f"[Game Launcher] 游戏进程已启动，PID: {process.pid}")
        return True, f"游戏已启动 (PID: {process.pid})"
        
    except Exception as e:
        error_msg = f"启动游戏失败: {str(e)}"
        print(f"[Game Launcher] {error_msg}")
        return False, error_msg


def open_browser():
    """自动打开浏览器"""
    url = f"http://localhost:{PORT}"
    print(f"[Web Server] 正在打开浏览器: {url}")
    webbrowser.open(url)


def main():
    """主函数"""
    print("=" * 60)
    print("  Dangerous Dave Web Launcher")
    print("  危险的戴夫 - 游戏网页启动器")
    print("=" * 60)
    print()
    
    # 检查游戏文件
    if not GAME_SCRIPT.exists():
        print(f"[错误] 找不到游戏文件: {GAME_SCRIPT}")
        print("[错误] 请确保游戏文件存在后再启动服务器")
        input("按回车键退出...")
        return 1
    
    print(f"[信息] 游戏文件: {GAME_SCRIPT}")
    print(f"[信息] 虚拟环境: {VENV_PYTHON}")
    print()
    
    # 创建服务器
    with socketserver.TCPServer(("", PORT), GameHandler) as httpd:
        print(f"[服务器] 启动成功!")
        print(f"[服务器] 访问地址: http://localhost:{PORT}")
        print(f"[服务器] 按 Ctrl+C 停止服务器")
        print()
        
        # 自动打开浏览器
        open_browser()
        
        try:
            # 开始服务
            httpd.serve_forever()
        except KeyboardInterrupt:
            print()
            print("[服务器] 正在关闭...")
            httpd.shutdown()
            print("[服务器] 已停止")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
