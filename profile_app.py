import gradio as gr

def create_profile(name: str, age: int, score: float, is_member: bool) -> str:
    membership = "회원" if is_member else "비회원"
    return (
        f"이름: {name}\n"
        f"나이: {age}세\n"
        f"점수: {score:.1f}점\n"
        f"상태: {membership}"
    )

demo = gr.Interface(
    fn=create_profile,
    inputs=[
        gr.Textbox(label="이름", placeholder="홍길동"),
        gr.Number(label="나이", value=25, minimum=0, maximum=120),
        gr.Slider(label="점수", minimum=0.0, maximum=100.0, value=75.0, step=0.5),
        gr.Checkbox(label="회원 여부"),
    ],
    outputs=gr.Textbox(label="프로필", lines=4),
    title="프로필 생성기",
)
demo.launch()
