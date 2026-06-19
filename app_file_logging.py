import gradio as gr
import logging
from logging.handlers import RotatingFileHandler
import os

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("gradio_app")
logger.setLevel(logging.INFO)

# 콘솔 핸들러
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# 파일 핸들러 (최대 5MB, 3개 백업)
file_handler = RotatingFileHandler(
    "logs/app.log",
    maxBytes=5 * 1024 * 1024,
    backupCount=3,
    encoding="utf-8",
)
file_handler.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

def analyze(text, request: gr.Request):
    username = getattr(request, "username", "anonymous")
    logger.info(f"사용자={username}, 입력길이={len(text)}")
    return text.upper()

demo = gr.Interface(fn=analyze, inputs="text", outputs="text")
demo.launch()
