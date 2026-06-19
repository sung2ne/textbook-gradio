from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import gradio as gr
import uvicorn
import os

app = FastAPI()
bearer_scheme = HTTPBearer()

VALID_TOKEN = os.getenv("APP_TOKEN", "my-secret-token")

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    if credentials.credentials != VALID_TOKEN:
        raise HTTPException(status_code=401, detail="유효하지 않은 토큰입니다.")
    return credentials.credentials

@app.get("/api/data")
def get_data(token: str = Depends(verify_token)):
    return {"data": "비공개 데이터"}

def process(text):
    return text.upper()

gradio_app = gr.Interface(fn=process, inputs="text", outputs="text")

# Gradio도 같은 verify_token으로 보호합니다.
app = gr.mount_gradio_app(
    app,
    gradio_app,
    path="/gradio",
    auth_dependency=verify_token,
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
