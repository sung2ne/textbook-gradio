import gradio as gr
from transformers import pipeline
import numpy as np

asr = pipeline("automatic-speech-recognition", model="openai/whisper-base")

def transcribe_stream(audio_chunk, accumulated_text):
    if audio_chunk is None:
        return accumulated_text
    sample_rate, audio_data = audio_chunk
    result = asr({"sampling_rate": sample_rate, "raw": audio_data.astype(np.float32)})
    new_text = result["text"]
    return (accumulated_text + " " + new_text).strip()

with gr.Blocks() as demo:
    gr.Markdown("## 실시간 음성 인식")
    audio = gr.Audio(sources=["microphone"], streaming=True, label="마이크")
    text_output = gr.Textbox(label="인식된 텍스트", lines=5)
    accumulated = gr.State("")

    audio.stream(
        transcribe_stream,
        inputs=[audio, accumulated],
        outputs=[text_output],
        stream_every=2.0,   # 2초마다 처리
        time_limit=30,      # 최대 30초
    )

demo.launch()
