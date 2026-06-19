import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def chat(message, history):
    messages = [{"role": "system", "content": "당신은 친절한 AI 어시스턴트입니다."}]
    for h in history:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
    )
    return response.choices[0].message.content

demo = gr.ChatInterface(fn=chat, title="GPT 챗봇")
demo.launch()
