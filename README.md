# Whisper 音频/视频转文字工具

这是一个基于 OpenAI Whisper 和 Gradio 的桌面应用，可以方便地将音频或视频文件转录为文字，并生成 `.txt` 和 `.srt` 字幕文件。

  <!-- 建议：运行程序后截个图，上传到 imgur.com 等图床，然后替换这里的URL -->

## ✨ 功能特性

- **高准确率**：使用 Whisper 的 `medium` 模型，在中英文识别上表现出色。
- **支持多种格式**：借助 FFmpeg，可以处理几乎所有的主流音频和视频文件 (如 `.mp3`, `.wav`, `.m4a`, `.mp4`, `.mkv`, `.mov` 等)。
- **友好的用户界面**：通过 Gradio 构建，操作直观，上传文件后一键转录。
- **多种格式输出**：
    - **纯文本** (`.txt`): 完整的转录内容。
    - **字幕文件** (`.srt`): 带精确时间轴的字幕，可用于视频制作。
- **智能端口选择**：程序会自动尝试多个端口，避免因端口被占用而无法启动。

## 🚀 快速开始

请确保你的电脑上已经安装了 **Python 3.9+** 和 **Git**。

### 1. 安装 FFmpeg

Whisper 需要 FFmpeg 来处理音频。

- **Windows**:
    1. 前往 [FFmpeg 官网下载页面](https://ffmpeg.org/download.html)。
    2. 下载适用于 Windows 的 `release` 版本 (例如 `ffmpeg-release-full.7z`)。
    3. 解压后，找到 `bin` 文件夹，里面有 `ffmpeg.exe`。
    4. **重要**：将这个 `bin` 文件夹的完整路径添加到系统的**环境变量 `PATH`** 中。

### 2. 克隆并设置项目

打开你的终端 (命令行工具)，执行以下命令：

```bash
# 1. 克隆项目到本地
git clone https://github.com/你的用户名/你的仓库名.git

# 2. 进入项目目录
cd Python-Audio-Transcription

# 3. (推荐) 创建并激活一个虚拟环境
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
# source venv/bin/activate

# 4. 安装所有依赖库
pip install -r requirements.txt
```

### 3. 下载 Whisper 模型

第一次运行前，需要下载 `medium` 模型 (约 1.5 GB)。运行以下脚本来自动下载：

```bash
python download_model.py
```
脚本会自动从 Hugging Face 的镜像下载模型文件到本地缓存中，请耐心等待。

### 4. 运行程序

一切就绪！运行主程序：

```bash
python main.py
```

程序启动后，会自动在你的默认浏览器中打开操作界面。现在你可以上传文件并开始转录了！

## 📝 使用说明

1.  在浏览器界面中，点击或拖拽文件到上传区域。
2.  点击 **"开始转录"** 按钮。
3.  等待处理完成，转录结果会显示在文本框中。
4.  你可以在右侧下载生成的 `.txt` 和 `.srt` 文件。所有生成的文件也会保存在项目根目录下的 `output_files` 文件夹中。

---
*该项目基于 [OpenAI Whisper](https://github.com/openai/whisper) 构建。*