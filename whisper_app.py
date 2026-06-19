import gradio as gr
from transformers import pipeline

# 모델 로드 (첫 실행 시 약 74MB 다운로드)
asr = pipeline("automatic-speech-recognition", model="openai/whisper-base")

def transcribe(audio):
    if audio is None:
        return "음성을 입력해주세요."
    result = asr(audio)
    return result["text"]

demo = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(sources=["microphone", "upload"], type="filepath", label="음성 입력"),
    outputs=gr.Textbox(label="변환된 텍스트", lines=5),
    title="음성 인식기 (Whisper)",
    description="마이크로 녹음하거나 오디오 파일을 업로드하면 텍스트로 변환합니다.",
)
demo.launch()
