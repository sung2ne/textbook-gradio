from fastapi import FastAPI
import gradio as gr
import uvicorn

# FastAPI 앱
app = FastAPI()

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/info")
def info():
    return {"name": "My AI App", "version": "1.0.0"}

# Gradio 앱
def greet(name):
    return f"안녕하세요, {name}님!"

gradio_app = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="이름"),
    outputs=gr.Textbox(label="인사"),
)

# FastAPI에 Gradio 마운트
app = gr.mount_gradio_app(app, gradio_app, path="/gradio")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
