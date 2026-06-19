from dotenv import load_dotenv
import os
import gradio as gr

# .env 파일 로드 (코드 최상단에서 호출)
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY 환경변수가 설정되지 않았습니다.")

def chat(message):
    # OPENAI_API_KEY 사용
    return f"응답: {message}"

demo = gr.Interface(fn=chat, inputs="text", outputs="text")
demo.launch()
