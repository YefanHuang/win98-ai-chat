# 🌸 Windows 98 AI Chat - 童年梦核版

这是一个专门为 Windows 98 虚拟机环境（以及同时代老系统）打造的 AI 聊天客户端。它采用了带有强烈“童年梦核”色彩的设计，并通过一个宿主机代理脚本，完美解决了老旧系统的 HTTPS 证书不支持、网络通信报错以及乱码等问题，让未来的大语言模型可以“穿越”回 1998 年的夏天和你对话。

## 📦 目录结构

*   `host_proxy.py`：运行在宿主机（如 Mac / Windows 10+）上的 Python 代理中转服务。负责将 HTTP 请求转换为现代的 HTTPS 请求，并发送给 AI 平台。
*   `DelphiClient/`：包含了所有的前端界面文件。
    *   `DelphiAIChat.dpr`, `MainForm.pas`, `MainForm.dfm`：可以在 Windows 98 内原生使用 Delphi 7 编译的桌面端客户端源码。
    *   `chat.html`：无需编译，可直接在 IE5 浏览器中打开的网页版。
    *   `bg.bmp` / `dreamcore_day.png`：梦核风格的背景图和壁纸。

---

## 🚀 部署与使用教程

### 第一步：在宿主机配置代理服务

由于 Windows 98 无法直接访问现代的 HTTPS API（如 OpenAI, SiliconFlow 等），我们必须在你的物理机（宿主机）上运行 `host_proxy.py`。

1.  用文本编辑器打开 `host_proxy.py`。
2.  找到文件底部的配置区域（大约在第 356 行左右）：
    ```python
    QWEN_URL = "YOUR_BASE_URL_HERE (e.g., https://api.siliconflow.cn/v1/chat/completions)"
    QWEN_MODEL = "YOUR_MODEL_NAME_HERE"
    QWEN_KEY = "YOUR_API_KEY_HERE"
    ```
3.  将其替换为你自己的 API Base URL、模型名称以及你的 API Key。
4.  在宿主机的终端（Terminal 或 CMD）中运行：
    ```bash
    python3 host_proxy.py
    ```
5.  启动后，终端会打印出一个局域网 IP（例如 `http://172.16.144.1:8000/chat`），请记下这个地址，接下来在虚拟机中会用到。

*(可选：你也可以运行 `python3 host_proxy.py --interactive` 启动交互式菜单，在菜单中输入你的 API Key。)*

### 第二步：在 Windows 98 中体验

你可以选择 **网页版** 或 **桌面端程序版** 来进行对话。所有的通信都将通过你刚刚在宿主机建立的代理服务。

#### 🌐 选项 A：使用 IE5 网页版
1.  将整个 `DelphiClient` 文件夹复制到你的 Windows 98 虚拟机中。
2.  用 IE 浏览器直接打开 `chat.html`。
3.  网页已经默认配置了童年梦核的背景。如果你发现无法发送消息，请确保 HTML 中发送请求的 IP 地址与 `host_proxy.py` 打印出的 IP 地址一致。

#### 💻 选项 B：使用 Delphi 7 原生编译桌面端
1.  将 `DelphiClient` 文件夹复制到 Windows 98 虚拟机中。
2.  确保虚拟机中已安装 **Borland Delphi 7**。
3.  双击 `DelphiAIChat.dpr` 打开工程。
4.  按下 `F9` 编译并运行。
5.  在界面顶部的文本框中，输入宿主机代理的 URL（如 `http://172.16.144.1:8000/chat`）。
6.  在下方输入框中发送文字，即可开始穿越时空的对话。

*(注：源码 `MainForm.pas` 已经特意保存为了 GBK 编码，以防在 Windows 98 环境下出现中文字符串乱码。)*

### 🎁 额外彩蛋：设置梦核壁纸

在你的 Windows 98 浏览器中访问 `http://你的宿主机IP:8000/download`，即可直接下载并一键设置为系统墙纸，完美复刻 1998 年夏天的记忆。
