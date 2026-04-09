#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import http.server
import socketserver
import os
import webbrowser
from urllib.parse import urlparse

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        # 如果请求根路径，返回index.html
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()

def start_server(port=8888):
    # 切换到当前目录
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    handler = MyHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"🚀 服务器启动成功!")
            print(f"📍 地址: http://localhost:{port}/")
            print(f"📍 地址: http://127.0.0.1:{port}/")
            print(f"🔗 测试页面: http://localhost:{port}/public/test.html")
            print("按 Ctrl+C 停止服务器")
            
            # 自动打开浏览器
            try:
                webbrowser.open(f'http://localhost:{port}/')
            except:
                pass
                
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 10048:  # 端口被占用
            print(f"❌ 端口 {port} 被占用，尝试端口 {port+1}")
            start_server(port+1)
        else:
            print(f"❌ 启动服务器失败: {e}")

if __name__ == "__main__":
    start_server()
