import gradio as gr

def classify(image):
    # 실제로는 모델이 예측한 결과를 반환합니다
    return {"고양이": 0.85, "강아지": 0.10, "새": 0.05}

demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(label="이미지 업로드", type="pil"),
    outputs=gr.Label(label="분류 결과", num_top_classes=3),
)
demo.launch()
