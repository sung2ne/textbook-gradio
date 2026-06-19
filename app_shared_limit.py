import gradio as gr
import time

def task_a(text):
    time.sleep(2)
    return f"A: {text}"

def task_b(text):
    time.sleep(2)
    return f"B: {text}"

with gr.Blocks() as demo:
    with gr.Row():
        inp_a = gr.Textbox(label="A 입력")
        out_a = gr.Textbox(label="A 결과")
    btn_a = gr.Button("A 실행")

    with gr.Row():
        inp_b = gr.Textbox(label="B 입력")
        out_b = gr.Textbox(label="B 결과")
    btn_b = gr.Button("B 실행")

    # task_a와 task_b가 "gpu" 풀을 공유 (합쳐서 최대 1개 동시 실행)
    btn_a.click(
        fn=task_a,
        inputs=inp_a,
        outputs=out_a,
        concurrency_id="gpu",
        concurrency_limit=1,
    )
    btn_b.click(
        fn=task_b,
        inputs=inp_b,
        outputs=out_b,
        concurrency_id="gpu",
    )

demo.queue()
demo.launch()
