import http.server
import socket
import socketserver
import sys
import os

def find_free_port(start_port=8080, max_attempts=100):
    port = start_port
    while port < start_port + max_attempts:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return port
        except OSError:
            port += 1
    raise Exception("无法找到可用端口")

def start_server(folder_path):
    if not os.path.exists(folder_path):
        print(f"错误: 文件夹不存在 - {folder_path}")
        return
    
    os.chdir(folder_path)
    
    port = 8081
    
    print(f"项目路径: {folder_path}")
    print(f"服务器端口: {port}")
    print(f"请访问: http://localhost:{port}/")
    print("-" * 40)
    
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", port), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务器已停止")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_folder = sys.argv[1]
    else:
        target_folder = os.getcwd()
    
    start_server(target_folder)
