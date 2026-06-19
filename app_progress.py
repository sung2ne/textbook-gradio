import gradio as gr
import time

def batch_process(items_text, progress=gr.Progress()):
    items = [item.strip() for item in items_text.split("\n") if item.strip()]

    if not items:
        raise gr.Error("처리할 항목을 입력해주세요. 줄바꿈으로 구분하세요.")

    results = []
    for i, item in enumerate(items):
        # 0.0 ~ 1.0 사이 값으로 진행률 업데이트
        progress(i / len(items), desc=f"처리 중... ({i + 1}/{len(items)})")
        time.sleep(0.5)  # 실제 처리 로직 대신 대기
        results.append(item.upper())

    # 완료 상태로 업데이트
    progress(1.0, desc="완료!")
    return "\n".join(results)

demo = gr.Interface(
    fn=batch_process,
    inputs=gr.Textbox(
        label="처리할 항목 (줄바꿈으로 구분)",
        lines=5,
        placeholder="항목1\n항목2\n항목3",
    ),
    outputs=gr.Textbox(label="결과", lines=5),
)

demo.launch()
