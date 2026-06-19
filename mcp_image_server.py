import gradio as gr
from PIL import Image
import numpy as np

def classify_image(image: Image.Image, top_k: int = 3) -> str:
    """
    이미지를 분석하여 상위 k개의 카테고리를 반환합니다.

    Args:
        image: 분류할 이미지. JPEG, PNG 형식 지원.
        top_k: 반환할 상위 카테고리 수. 기본값 3, 최대 10.

    Returns:
        카테고리와 신뢰도를 줄바꿈으로 구분한 문자열.
    """
    # 실제 모델 추론 로직
    return "고양이: 95.2%\n동물: 99.1%\n포유류: 97.8%"

demo = gr.Interface(
    fn=classify_image,
    inputs=[
        gr.Image(type="pil", label="이미지"),
        gr.Slider(1, 10, value=3, step=1, label="상위 k개"),
    ],
    outputs=gr.Textbox(label="분류 결과"),
)

demo.launch(mcp_server=True)
