from fastapi import FastAPI
from pydantic import BaseModel
import gradio as gr
import uvicorn

# 모델을 한 번만 로드합니다.
class SentimentModel:
    def predict(self, text: str) -> str:
        if "좋" in text or "최고" in text:
            return "긍정"
        elif "나쁘" in text or "싫" in text:
            return "부정"
        return "중립"

model = SentimentModel()

# FastAPI
app = FastAPI()

class TextInput(BaseModel):
    text: str

@app.post("/api/sentiment")
def api_sentiment(body: TextInput):
    result = model.predict(body.text)
    return {"sentiment": result, "text": body.text}

# Gradio (같은 model 객체 사용)
def gradio_sentiment(text):
    return model.predict(text)

gradio_app = gr.Interface(
    fn=gradio_sentiment,
    inputs=gr.Textbox(label="텍스트 입력"),
    outputs=gr.Label(label="감정 분석 결과"),
)

app = gr.mount_gradio_app(app, gradio_app, path="/gradio")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
