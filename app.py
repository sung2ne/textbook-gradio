import gradio as gr
import os

def greet(name):
    return f"안녕하세요, {name}님!"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",  # 외부 접근 허용 (필수!)
        server_port=int(os.getenv("PORT", 7860)),
    )
