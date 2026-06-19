import gradio as gr
import time

def gpu_inference(text):
    # GPU 추론 시뮬레이션
    time.sleep(2)
    return f"결과: {text.upper()}"

with gr.Blocks() as demo:
    inp = gr.Textbox(label="입력")
    out = gr.Textbox(label="결과")
    btn = gr.Button("실행")

    btn.click(
        fn=gpu_inference,
        inputs=inp,
        outputs=out,
        concurrency_limit=1,  # 동시에 최대 1개만 처리
    )

demo.queue()
demo.launch()
