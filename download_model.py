import whisper
import os

# 设置使用国内镜像（如果可用）
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

model_name = "medium"  # <--- 改为 "medium"

print(f"开始下载 {model_name} 模型...")
print("文件较大 (约 769MB)，请耐心等待。")

try:
    model = whisper.load_model(model_name)
    print(f"\n✓ {model_name} 模型下载成功！")
    print("现在可以运行 main.py 了")
except Exception as e:
    print(f"\n✗ 下载失败: {e}")
    print("建议：")
    print("1. 检查网络连接")
    print("2. 使用 VPN 或代理")
    print("3. 或者先使用 'tiny' 模型测试")