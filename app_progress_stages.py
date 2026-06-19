import gradio as gr
import time

def multi_stage_process(text, progress=gr.Progress()):
    # 1단계: 전처리
    progress(0, desc="1단계: 텍스트 전처리 중...")
    time.sleep(1)
    cleaned = text.strip().lower()

    # 2단계: 분석
    progress(0.4, desc="2단계: 분석 중...")
    time.sleep(1)
    word_count = len(cleaned.split())

    # 3단계: 후처리
    progress(0.8, desc="3단계: 결과 생성 중...")
    time.sleep(0.5)

    progress(1.0, desc="완료!")
    return f"단어 수: {word_count}\n처리된 텍스트: {cleaned}"

demo = gr.Interface(
    fn=multi_stage_process,
    inputs=gr.Textbox(label="텍스트"),
    outputs=gr.Textbox(label="분석 결과"),
)

demo.launch()
