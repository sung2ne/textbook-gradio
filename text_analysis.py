import gradio as gr

def analyze(text: str) -> tuple[int, int, str]:
    word_count = len(text.split())
    char_count = len(text)
    preview = text[:50] + "..." if len(text) > 50 else text
    return word_count, char_count, preview

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(label="분석할 텍스트", lines=4, placeholder="텍스트를 입력하세요"),
    outputs=[
        gr.Number(label="단어 수"),
        gr.Number(label="글자 수"),
        gr.Textbox(label="미리보기"),
    ],
    title="텍스트 분석기",
    examples=[
        ["Gradio는 Python으로 ML 앱을 쉽게 만드는 라이브러리입니다."],
        ["빠른 갈색 여우가 게으른 개를 뛰어넘습니다."],
        ["Hello, World! This is a Gradio example."],
    ],
    cache_examples=True,
)
demo.launch()
