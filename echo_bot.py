import gradio as gr

def echo(message, history):
    return f"에코: {message}"

demo = gr.ChatInterface(
    fn=echo,
    title="에코 챗봇",
    description="입력한 내용을 그대로 반복합니다.",
    examples=["안녕하세요", "오늘 날씨는?", "Gradio가 뭔가요?"],
)
demo.launch()
