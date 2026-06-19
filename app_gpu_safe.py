import gradio as gr

# 모델 로드는 한 번만
print("모델 로딩 중...")
# model = load_model(...)  # 실제 모델 로드
print("모델 로드 완료.")

def inference(image):
    # GPU 추론
    # result = model.predict(image)
    return "추론 결과"

with gr.Blocks() as demo:
    inp = gr.Image(type="pil")
    out = gr.Textbox()
    btn = gr.Button("분석")

    btn.click(
        fn=inference,
        inputs=inp,
        outputs=out,
        concurrency_limit=1,       # 동시 추론 1개로 제한
        concurrency_id="gpu_pool", # GPU 풀 공유
    )

# max_size: 큐 최대 대기 수
# api_open: API 직접 호출 허용 여부 (False면 UI 통해서만)
demo.queue(max_size=20, api_open=False)
demo.launch()
