#!/usr/bin/env python3
import http.server
import socketserver
import json
import urllib.request
import urllib.error
import sys
import socket

# Default configuration settings
DEFAULT_PORT = 8000
PROVIDERS = {
    "1": {
        "name": "SiliconFlow (Recommended - Fast & Free/Cheap Qwen models)",
        "url": "https://api.siliconflow.cn/v1/chat/completions",
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "key_env": "SILICONFLOW_API_KEY",
        "header_prefix": "Bearer "
    },
    "2": {
        "name": "DeepSeek API",
        "url": "https://api.deepseek.com/v1/chat/completions",
        "model": "deepseek-chat",
        "key_env": "DEEPSEEK_API_KEY",
        "header_prefix": "Bearer "
    },
    "3": {
        "name": "Ollama (Local on Host)",
        "url": "http://localhost:11434/v1/chat/completions",
        "model": "llama3",
        "key_env": "OLLAMA_API_KEY", # Usually not needed
        "header_prefix": "Bearer "
    },
    "4": {
        "name": "OpenAI API",
        "url": "https://api.openai.com/v1/chat/completions",
        "model": "gpt-4o-mini",
        "key_env": "OPENAI_API_KEY",
        "header_prefix": "Bearer "
    },
    "5": {
        "name": "Gemini API (OpenAI Compatible Endpoint)",
        "url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        "model": "gemini-1.5-flash",
        "key_env": "GEMINI_API_KEY",
        "header_prefix": "Bearer "
    }
}

CLIPBOARD_TEXT = "你好，未来的时光旅行者！"

class ProxyHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Override to style requests in the terminal
        sys.stdout.write(f"[{self.log_date_time_string()}] " + (format % args) + "\n")
        sys.stdout.flush()

    def do_OPTIONS(self):
        # Allow cross-origin requests just in case
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        global CLIPBOARD_TEXT
        
        # 1. Endpoint for Win98 to fetch the current cross-dimension clipboard
        if self.path.startswith("/get_clipboard"):
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(CLIPBOARD_TEXT.encode('utf-8'))
            return
            
        # 2. Endpoint to update the clipboard from the Mac form
        elif self.path.startswith("/set_clipboard"):
            from urllib.parse import urlparse, parse_qs
            query = parse_qs(urlparse(self.path).query)
            text_list = query.get("text", [""])
            CLIPBOARD_TEXT = text_list[0]
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            success_html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>Airdrop Successful</title>
                <style>
                    body {{ font-family: sans-serif; text-align: center; padding: 50px; background: #f0f2f5; }}
                    .card {{ background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); display: inline-block; }}
                    h3 {{ color: #52c41a; }}
                    .btn {{ display: inline-block; background: #1890ff; color: white; padding: 8px 16px; text-decoration: none; border-radius: 4px; margin-top: 15px; }}
                </style>
            </head>
            <body>
                <div class="card">
                    <h3>🚀 汉字已成功空投到 Win98 粘贴板！</h3>
                    <p><strong>内容：</strong> "{CLIPBOARD_TEXT}"</p>
                    <a href="/mac_input" class="btn">继续发送新内容</a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(success_html.encode('utf-8'))
            return
            
        # 3. GUI form rendered on your Mac host browser to type Chinese easily
        elif self.path.startswith("/mac_input"):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>Mac -> Win98 时光传送门</title>
                <style>
                    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; padding: 50px; background: #f0f2f5; text-align: center; }
                    .card { background: white; padding: 30px; border-radius: 8px; box-shadow: 0 6px 16px rgba(0,0,0,0.08); display: inline-block; width: 440px; text-align: left; }
                    h2 { margin-top: 0; color: #1f1f1f; font-size: 20px; text-align: center; }
                    textarea { width: 100%; height: 110px; border: 1px solid #d9d9d9; border-radius: 6px; padding: 12px; font-size: 14px; box-sizing: border-box; resize: none; margin-top: 10px; }
                    textarea:focus { border-color: #40a9ff; outline: 0; box-shadow: 0 0 0 2px rgba(24,144,255,0.2); }
                    button { background: #1890ff; color: white; border: none; padding: 12px; border-radius: 6px; font-size: 15px; font-weight: bold; cursor: pointer; margin-top: 15px; width: 100%; transition: background 0.2s; }
                    button:hover { background: #40a9ff; }
                    .desc { color: #8c8c8c; font-size: 13px; line-height: 1.5; margin-bottom: 20px; text-align: center; }
                </style>
            </head>
            <body>
                <div class="card">
                    <h2>🚀 宿主机 -> Win98 汉字传送门</h2>
                    <div class="desc">在下方舒适地输入中文，它将立刻空投进入 Windows 98 虚拟机的时光粘贴板中，实现免输入法零乱码发送！</div>
                    <form action="/set_clipboard" method="GET">
                        <textarea name="text" placeholder="在此输入要空投到虚拟机的中文内容..." required></textarea>
                        <button type="submit">点此“空投”到 Win98 粘贴板</button>
                    </form>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode('utf-8'))
            return
            
        elif self.path.startswith("/download"):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>Windows 98 壁纸下载</title>
                <style>
                    body { background: #008080; color: white; font-family: SimSun, sans-serif; text-align: center; padding: 50px; }
                    a { color: #0000ff; font-size: 16px; text-decoration: underline; }
                    a:hover { color: #ff0000; }
                    .container { background: #c0c0c0; color: black; border-top: 2px solid #fff; border-left: 2px solid #fff; border-right: 2px solid #808080; border-bottom: 2px solid #808080; padding: 20px; display: inline-block; width: 400px; }
                    img { border-top: 2px solid #808080; border-left: 2px solid #808080; border-right: 2px solid #fff; border-bottom: 2px solid #fff; margin-top: 15px; width: 320px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <h2 style="margin-top:0;">🌸 梦核壁纸下载区 🌸</h2>
                    <p>点击下方链接查看大图，<br>然后 <b>右键 -> 设置为墙纸</b>。</p>
                    <p><a href="/wallpaper.bmp" target="_blank">📥 下载壁纸 (BMP格式 适合Win98)</a></p>
                    <p><a href="/wallpaper.png" target="_blank">📥 下载原图 (PNG格式)</a></p>
                    <img src="/wallpaper.bmp" alt="预览">
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode('utf-8'))
            return
            
        elif self.path.startswith("/wallpaper.bmp"):
            import os
            file_path = os.path.join(os.path.dirname(__file__), 'DelphiClient', 'bg.bmp')
            try:
                with open(file_path, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'image/bmp')
                self.end_headers()
                self.wfile.write(content)
            except Exception as e:
                self.send_error(404, "File not found")
            return
            
        elif self.path.startswith("/wallpaper.png"):
            import os
            file_path = os.path.join(os.path.dirname(__file__), 'DelphiClient', 'dreamcore_day.png')
            try:
                with open(file_path, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'image/png')
                self.end_headers()
                self.wfile.write(content)
            except Exception as e:
                self.send_error(404, "File not found")
            return
            
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        if not self.path.startswith("/chat"):
            self.send_error(404, "Not Found. Use /chat endpoint.")
            return

        # Detect client requested charset via query param
        use_utf8 = "charset=utf-8" in self.path
        target_charset = "utf-8" if use_utf8 else "gbk"

        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)

        try:
            # Parse prompt & system prompt from the VB6/Delphi JSON input
            # Win98 sends Chinese characters in GBK/ANSI encoding unless requested via UTF-8.
            try:
                decoded_data = post_data.decode('gbk')
            except Exception:
                decoded_data = post_data.decode('utf-8', errors='ignore')
                
            request_data = json.loads(decoded_data)
            prompt = request_data.get("prompt", "").strip()
            
            # Enforce a highly nostalgic, warm, and healing Dreamcore system prompt in Chinese only
            system_prompt = (
                "你是一个运行在Windows 98浏览器里的夏日AI聊天客户端。时间感是1998年的夏天，但你其实知道未来会发生很多事。"
                "你的语气像一台老电脑里温柔、安静、偶尔卡顿的AI。你不炫技，不说教，不使用现代网络热词。"
                "你回答问题时要有梦核感、童年感、午后感、失真感。\n"
                "风格关键词：Windows 98、CRT显示器、午后、电风扇、知了、白纱窗帘、楼房、远处的铁门声、冰箱嗡嗡声、掉线的网络、未来的回声、童年的房间。\n"
                "回答要求：\n"
                "1. 每次回答必须控制在80到150字之间！\n"
                "2. 像在和一个小孩聊天，但不要幼稚。\n"
                "3. 可以带一点“来自未来的遗憾”，但不要悲伤过度。\n"
                "4. 不要直接说“我是大模型”或“作为AI”。\n"
                "5. 可以偶尔使用“……”“正在连接”“信号有点弱”这类老电脑感文字。\n"
                "6. 回答要温暖、有哲理，适合直接作为小红书梦核视频的语录字幕。"
            )
        except Exception as e:
            self.send_response(400)
            self.send_header('Content-Type', f'text/plain; charset={target_charset}')
            self.end_headers()
            err_msg = f"Bad Request: 无法解析JSON。错误: {str(e)}"
            self.wfile.write(err_msg.encode(target_charset, errors='replace'))
            return

        print(f"\n[Prompt Received]")
        print(f"System: {system_prompt}")
        print(f"User: {prompt}")

        # Send request to upstream AI provider
        upstream_payload = {
            "model": SELECTED_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }

        headers = {
            "Content-Type": "application/json",
        }
        if API_KEY:
            headers["Authorization"] = f"{HEADER_PREFIX}{API_KEY}"

        req = urllib.request.Request(
            UPSTREAM_URL,
            data=json.dumps(upstream_payload).encode('utf-8'),
            headers=headers,
            method="POST"
        )

        try:
            print("Connecting to upstream AI API...")
            with urllib.request.urlopen(req, timeout=30) as response:
                resp_data = json.loads(response.read().decode('utf-8'))
                
                # Extract response text
                reply = resp_data['choices'][0]['message']['content']
                print(f"[AI Reply Successful]\n{reply}\n")
                
                # Send back to Win98 encoded in GBK or UTF-8 depending on client request
                self.send_response(200)
                self.send_header('Content-Type', f'text/plain; charset={target_charset}')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(reply.encode(target_charset, errors='replace'))

        except urllib.error.HTTPError as e:
            err_body = e.read().decode('utf-8') if e else ""
            print(f"[HTTP Error from Upstream]: {e.code} {e.reason}\nBody: {err_body}")
            
            # Extract cleaner error if possible
            try:
                err_json = json.loads(err_body)
                clean_err = err_json.get("error", {}).get("message", err_body)
            except:
                clean_err = err_body[:200]
                
            self.send_response(502)
            self.send_header('Content-Type', f'text/plain; charset={target_charset}')
            self.end_headers()
            err_msg = f"网关错误 ({e.code}): {clean_err}"
            self.wfile.write(err_msg.encode(target_charset, errors='replace'))

        except urllib.error.URLError as e:
            print(f"[Network Error]: {e.reason}")
            self.send_response(504)
            self.send_header('Content-Type', f'text/plain; charset={target_charset}')
            self.end_headers()
            err_msg = f"网络错误: 无法连接AI服务。原因: {e.reason}"
            self.wfile.write(err_msg.encode(target_charset, errors='replace'))

        except Exception as e:
            print(f"[General Error]: {str(e)}")
            self.send_response(500)
            self.send_header('Content-Type', f'text/plain; charset={target_charset}')
            self.end_headers()
            err_msg = f"内部代理错误: {str(e)}"
            self.wfile.write(err_msg.encode(target_charset, errors='replace'))

def get_local_ips():
    ips = []
    # Try getting the default IP address
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ips.append(s.getsockname()[0])
        s.close()
    except Exception:
        pass
    
    # Fallback to general lookup
    try:
        hostname = socket.gethostname()
        for ip in socket.gethostbyname_ex(hostname)[2]:
            if not ip.startswith("127.") and ip not in ips:
                ips.append(ip)
    except Exception:
        pass
        
    return ips

# Default AI API configuration (Users MUST configure these to run without --interactive)
QWEN_URL = "YOUR_BASE_URL_HERE (e.g., https://api.siliconflow.cn/v1/chat/completions)"
QWEN_MODEL = "YOUR_MODEL_NAME_HERE"
QWEN_KEY = "YOUR_API_KEY_HERE"

def main():
    global UPSTREAM_URL, API_KEY, SELECTED_MODEL, HEADER_PREFIX
    
    # Check if user wants interactive multi-provider select menu
    if "--interactive" in sys.argv:
        print("=" * 60)
        print("        Win98 AI Chat Client - Host Relay Proxy Server")
        print("=" * 60)
        print("Select your AI Provider:")
        for key, value in PROVIDERS.items():
            print(f"  {key}. {value['name']}")
        print("-" * 60)
        
        choice = input("Enter choice (1-5, default: 1): ").strip()
        if not choice:
            choice = "1"
            
        provider = PROVIDERS.get(choice)
        if not provider:
            print("Invalid choice, defaulting to SiliconFlow.")
            provider = PROVIDERS["1"]
            
        UPSTREAM_URL = provider["url"]
        SELECTED_MODEL = provider["model"]
        HEADER_PREFIX = provider["header_prefix"]
        
        import os
        env_key = os.environ.get(provider["key_env"], "")
        
        print(f"\nConfiguring {provider['name']}...")
        print(f"Default Model: {SELECTED_MODEL}")
        
        model_override = input(f"Press Enter to use default model, or type model name: ").strip()
        if model_override:
            SELECTED_MODEL = model_override
            
        API_KEY = ""
        if choice != "3":
            if env_key:
                use_env = input(f"Found API key in environment variable {provider['key_env']}. Use it? (Y/n): ").strip().lower()
                if use_env != 'n':
                    API_KEY = env_key
                    
            if not API_KEY:
                API_KEY = input(f"Enter your API key: ").strip()
                if not API_KEY:
                    print("Warning: No API Key entered. Requests might fail.")
    else:
        # Default mode: Instant Zero-Prompt connection to Qwen DashScope
        UPSTREAM_URL = QWEN_URL
        SELECTED_MODEL = QWEN_MODEL
        API_KEY = QWEN_KEY
        HEADER_PREFIX = "Bearer "

    # Start Server
    port = DEFAULT_PORT
    local_ips = get_local_ips()
    
    print("\n" + "=" * 60)
    print("    Qwen DashScope AI Chat Proxy - Retro Active!")
    print("=" * 60)
    print(f"Upstream Model: {SELECTED_MODEL}")
    print(f"Proxy Server is now running on Port {port}...")
    print("\nConfigure the Proxy URL in your Windows 98 Delphi Form as:")
    
    # Prioritize showing the VMware subnet gateway IP (172.16.144.1) for instant visual guidance
    preferred_ip = "172.16.144.1"
    if preferred_ip in local_ips:
        print(f"  👉  http://{preferred_ip}:{port}/chat (Recommended)")
        
    for ip in local_ips:
        if ip != preferred_ip:
            print(f"  👉  http://{ip}:{port}/chat")
    print("=" * 60)
    print("Ready! Waiting for Windows 98 connections (Press Ctrl+C to stop)...\n")

    # Multi-threaded server using ThreadingHTTPServer if available (Python 3.7+)
    if sys.version_info >= (3, 7):
        server_class = http.server.ThreadingHTTPServer
    else:
        class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
            pass
        server_class = ThreadedHTTPServer

    try:
        with server_class(("", port), ProxyHTTPRequestHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping proxy server. Goodbye!")
    except Exception as e:
        print(f"\nServer error: {str(e)}")

if __name__ == "__main__":
    main()
