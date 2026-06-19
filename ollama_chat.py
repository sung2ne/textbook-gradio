import gradio as gr
from openai import OpenAI

# Ollama는 OpenAI 호환 API를 제공 (base_url만 변경)
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def chat(message, history):
    messages = [{"role": "system", "content": "당신은 친절한 AI 어시스턴트입니다."}]
    for h in history:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="llama3.2",
        messages=messages,
    )
    return response.choices[0].message.content

demo = gr.ChatInterface(fn=chat, title="로컬 LLM 챗봇")
demo.launch()
