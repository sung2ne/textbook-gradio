import json
import tempfile
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def chat_stream(message, history):
    messages = [{"role": "system", "content": "당신은 친절한 AI 어시스턴트입니다."}]
    for h in history:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": message})

    stream = client.chat.completions.create(
        model="gpt-4o-mini", messages=messages, stream=True
    )
    partial = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            partial += chunk.choices[0].delta.content
            yield partial

def export_as_json(history):
    if not history:
        return None
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False, encoding="utf-8"
    ) as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
        return f.name

def export_as_markdown(history):
    if not history:
        return None
    lines = ["# 대화 기록\n"]
    for msg in history:
        role = "사용자" if msg["role"] == "user" else "어시스턴트"
        lines.append(f"**{role}**: {msg['content']}\n")
    content = "\n".join(lines)
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".md", delete=False, encoding="utf-8"
    ) as f:
        f.write(content)
        return f.name

with gr.Blocks(title="대화 저장 챗봇") as demo:
    gr.Markdown("## LLM 챗봇")

    chatbot = gr.Chatbot(height=400, type="messages")
    msg = gr.Textbox(placeholder="메시지를 입력하세요...", show_label=False)

    with gr.Row():
        clear_btn = gr.ClearButton([msg, chatbot], value="대화 초기화")
        json_btn = gr.Button("JSON으로 저장")
        md_btn = gr.Button("마크다운으로 저장")

    download_file = gr.File(label="다운로드", visible=False)

    msg.submit(
        chat_stream,
        inputs=[msg, chatbot],
        outputs=[chatbot],
    ).then(lambda: "", outputs=msg)

    json_btn.click(
        export_as_json,
        inputs=[chatbot],
        outputs=[download_file],
    ).then(lambda: gr.File(visible=True), outputs=[download_file])

    md_btn.click(
        export_as_markdown,
        inputs=[chatbot],
        outputs=[download_file],
    ).then(lambda: gr.File(visible=True), outputs=[download_file])

demo.launch()
