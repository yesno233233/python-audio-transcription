import whisper
import os
from pathlib import Path
import time
import gradio as gr
import socket
import sys
import logging
from typing import Any

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# ------------------ Whisper转录核心类 ------------------
class AudioTranscriber:
    def __init__(self, model_size: str = "medium") -> None:
        """初始化并加载指定的Whisper模型"""
        self.model_size = model_size
        self._model: Any | None = None

    def _ensure_model(self) -> Any:
        if self._model is None:
            logging.info("正在加载 Whisper %s 模型, 请稍候...", self.model_size)
            self._model = whisper.load_model(self.model_size)
            logging.info("模型加载成功！")
        return self._model

    def transcribe_file(self, audio_path: Path) -> dict[str, Any]:
        """转录单个音频/视频文件，强制使用简体中文"""
        path = Path(audio_path)
        if not path.exists():
            raise FileNotFoundError(f"音频文件未找到: {path}")
        logging.info("正在转录: %s", path.name)
        start_time = time.time()
        options = {"initial_prompt": "简体中文", "language": "zh"}
        result = self._ensure_model().transcribe(str(path), **options)
        logging.info("✓ 完成于 %.1f 秒", time.time() - start_time)
        return result

    def _format_timestamp(self, seconds):
        """将秒转换为SRT时间戳格式"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millisecs = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"

# ------------------ Gradio包装函数 ------------------
def transcribe_with_gradio(file_obj):
    """
    Gradio界面调用的主函数。
    输入：上传的文件对象
    输出：转录文本、txt文件、srt文件
    """
    if file_obj is None:
        return "错误：请先上传一个音频或视频文件。", None, None
    audio_file_path = Path(file_obj.name)
    logging.info("收到文件: %s", audio_file_path)
    try:
        result = transcriber.transcribe_file(audio_file_path)
        transcribed_text = result['text']
        base_name = audio_file_path.stem
        # 输出文件路径
        txt_output_path = output_dir / f"{base_name}_transcript.txt"
        srt_output_path = output_dir / f"{base_name}.srt"
        # 保存txt
        with txt_output_path.open('w', encoding='utf-8') as f:
            f.write(transcribed_text)
        # 保存srt
        with srt_output_path.open('w', encoding='utf-8') as f:
            for i, segment in enumerate(result['segments'], 1):
                start_time = transcriber._format_timestamp(segment['start'])
                end_time = transcriber._format_timestamp(segment['end'])
                f.write(f"{i}\n{start_time} --> {end_time}\n{segment['text'].strip()}\n\n")
        return transcribed_text, str(txt_output_path), str(srt_output_path)
    except Exception as e:
        logging.exception("处理文件时发生错误")
        return f"处理失败: {e}", None, None

# ------------------ 全局变量 ------------------
MODEL_TO_USE = "medium"
transcriber: AudioTranscriber = AudioTranscriber(model_size=MODEL_TO_USE)
output_dir = Path("output_files")
output_dir.mkdir(parents=True, exist_ok=True)

# ------------------ 创建并启动 Gradio 界面 ------------------
if __name__ == "__main__":
    with gr.Blocks() as demo:
        gr.Markdown("# 语音/视频转文字工具")
        gr.Markdown('上传音频或视频文件，点击"开始转录"按钮。支持中文，结果自动保存为txt和srt。')
        with gr.Row():
            with gr.Column():
                audio_input = gr.File(label="上传文件 (支持视频和音频)")
                submit_btn = gr.Button("开始转录")
            with gr.Column():
                transcription_output = gr.Textbox(label="转录结果")
                txt_file_output = gr.File(label="下载 .txt 文件")
                srt_file_output = gr.File(label="下载 .srt 字幕")
        submit_btn.click(
            fn=transcribe_with_gradio,
            inputs=audio_input,
            outputs=[transcription_output, txt_file_output, srt_file_output]
        )
    
    # --- 修改这里：尝试多个端口 ---
    logging.info("正在启动Gradio界面...")
    ports_to_try = [17860, 27860, 37860, 47860, 57860]  # 不常见的端口列表
    
    for port in ports_to_try:
        try:
            logging.info("尝试启动在端口 %d...", port)
            demo.launch(server_name="127.0.0.1", server_port=port, inbrowser=True)
            break  # 如果成功启动，跳出循环
        except Exception as exc:
            logging.warning("端口 %d 启动失败: %s", port, exc)
            if port == ports_to_try[-1]:  # 如果是最后一个端口
                logging.error("所有端口都尝试失败，请重启电脑或检查防火墙设置。")