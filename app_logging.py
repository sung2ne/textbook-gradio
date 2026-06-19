import gradio as gr
import logging
import time

# 로그 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

def process(text):
    logger.info(f"요청 수신: {len(text)}자")
    start = time.time()

    if not text.strip():
        logger.warning("빈 입력 감지")
        raise gr.Error("텍스트를 입력해주세요.")

    result = text.upper()
    elapsed = time.time() - start
    logger.info(f"처리 완료: {elapsed:.3f}초")

    return result

demo = gr.Interface(
    fn=process,
    inputs=gr.Textbox(label="텍스트"),
    outputs=gr.Textbox(label="결과"),
)

demo.launch()
