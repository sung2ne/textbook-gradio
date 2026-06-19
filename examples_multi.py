import gradio as gr

def process(name: str, age: int, agree: bool) -> str:
    membership = "동의" if agree else "미동의"
    return f"{name} ({age}세) - {membership}"

demo = gr.Interface(
    fn=process,
    inputs=[
        gr.Textbox(label="이름"),
        gr.Number(label="나이"),
        gr.Checkbox(label="약관 동의"),
    ],
    outputs=gr.Textbox(label="결과"),
    examples=[
        ["홍길동", 30, True],
        ["김철수", 25, False],
        ["이영희", 22, True],
    ],
)
demo.launch()
