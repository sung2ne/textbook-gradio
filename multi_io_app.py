import gradio as gr

def process(name: str, age: int, agree: bool) -> tuple[str, str]:
    greeting = f"안녕하세요, {name}님 ({age}세)!"
    status = "동의하셨습니다." if agree else "미동의 상태입니다."
    return greeting, status

demo = gr.Interface(
    fn=process,
    inputs=[
        gr.Textbox(label="이름"),
        gr.Number(label="나이", value=25),
        gr.Checkbox(label="약관 동의"),
    ],
    outputs=[
        gr.Textbox(label="인사말"),
        gr.Textbox(label="동의 상태"),
    ],
    title="회원 정보 확인",
)
demo.launch()
