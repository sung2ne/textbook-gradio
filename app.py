import os
import gradio as gr
from openai import OpenAI

# Secrets에서 자동으로 환경변수로 주입됩니다.
client = OpenAI()  # OPENAI_API_KEY 환경변수를 자동으로 읽습니다.

def chat(message):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": message}],
    )
    return response.choices[0].message.content

demo = gr.Interface(fn=chat, inputs="text", outputs="text")
demo.launch()
