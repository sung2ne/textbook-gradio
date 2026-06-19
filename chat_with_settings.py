import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def chat_with_settings(message, history, system_prompt, temperature, max_tokens):
    messages = [{"role": "system", "content": system_prompt}]
    for h in history:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": message})

    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
    )

    partial = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            partial += chunk.choices[0].delta.content
            yield partial

with gr.Blocks(title="챗봇 with 설정") as demo:
    gr.Markdown("## LLM 챗봇")

    with gr.Row():
        with gr.Column(scale=3):
            chatbot = gr.Chatbot(height=500, type="messages")
            msg = gr.Textbox(placeholder="메시지를 입력하세요...", show_label=False)
        with gr.Column(scale=1):
            gr.Markdown("### 설정")
            system_prompt = gr.Textbox(
                value="당신은 친절한 AI 어시스턴트입니다.",
                label="시스템 프롬프트",
                lines=3,
            )
            temperature = gr.Slider(0.0, 2.0, value=0.7, step=0.1, label="Temperature")
            max_tokens = gr.Slider(100, 2000, value=500, step=100, label="최대 토큰")
            clear_btn = gr.ClearButton([msg, chatbot], value="대화 초기화")

    msg.submit(
        chat_with_settings,
        inputs=[msg, chatbot, system_prompt, temperature, max_tokens],
        outputs=[chatbot],
    ).then(lambda: "", outputs=msg)

demo.launch()
