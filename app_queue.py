import gradio as gr
import time

def slow_process(text):
    time.sleep(3)  # 무거운 작업 시뮬레이션
    return text.upper()

demo = gr.Interface(
    fn=slow_process,
    inputs=gr.Textbox(label="입력"),
    outputs=gr.Textbox(label="결과"),
)

demo.queue()  # 큐 활성화
demo.launch()
