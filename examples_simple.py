import gradio as gr

def greet(name: str) -> str:
    return f"안녕하세요, {name}님!"

demo = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="이름"),
    outputs=gr.Textbox(label="인사말"),
    examples=["홍길동", "김철수", "이영희"],
)
demo.launch()
