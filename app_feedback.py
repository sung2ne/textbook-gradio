import gradio as gr
import time

def process(text):
    # 빈 입력 검사 (함수 중단)
    if not text.strip():
        raise gr.Error("텍스트를 입력해주세요.")

    # 경고 (함수 계속 실행)
    if len(text) > 500:
        gr.Warning("텍스트가 길어 처리 시간이 걸릴 수 있습니다.")

    # 실제 처리
    time.sleep(1)
    result = text.upper()

    # 완료 알림
    gr.Info("처리가 완료되었습니다.")
    return result

demo = gr.Interface(
    fn=process,
    inputs=gr.Textbox(label="텍스트 입력"),
    outputs=gr.Textbox(label="결과"),
)

demo.launch()
