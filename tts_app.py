import gradio as gr
import edge_tts
import asyncio
import tempfile

async def text_to_speech_async(text: str, voice: str) -> str:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        output_path = f.name
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)
    return output_path

def tts(text, voice):
    if not text.strip():
        return None
    voice_id = voices[voice]
    return asyncio.run(text_to_speech_async(text, voice_id))

voices = {
    "한국어 여성 (선하)": "ko-KR-SunHiNeural",
    "한국어 남성 (인준)": "ko-KR-InJoonNeural",
    "영어 여성 (Aria)": "en-US-AriaNeural",
}

demo = gr.Interface(
    fn=tts,
    inputs=[
        gr.Textbox(label="텍스트 입력", placeholder="읽어줄 텍스트를 입력하세요...", lines=3),
        gr.Dropdown(list(voices.keys()), value="한국어 여성 (선하)", label="음성 선택"),
    ],
    outputs=gr.Audio(label="생성된 음성", autoplay=True),
    title="텍스트 음성 변환 (TTS)",
)
demo.launch()
