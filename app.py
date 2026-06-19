import gradio as gr

def greet(name: str) -> str:
    return f"안녕하세요, {name}님!"

demo = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="이름을 입력하세요"),
    outputs=gr.Textbox(label="인사말"),
    title="인사 생성기",
    description="이름을 입력하면 한국어 인사말을 생성합니다.",
    article="이 앱은 Gradio 6.x를 사용하여 만들었습니다.",
)
demo.launch()
