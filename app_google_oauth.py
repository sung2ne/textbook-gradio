import os
import gradio as gr
from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import RedirectResponse
from authlib.integrations.starlette_client import OAuth
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

# 환경변수에서 Google OAuth 정보를 불러옵니다.
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-in-prod")

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)

oauth = OAuth()
oauth.register(
    name="google",
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
)

@app.get("/login")
async def login(request: Request):
    redirect_uri = request.url_for("auth_callback")
    return await oauth.google.authorize_redirect(request, redirect_uri)

@app.get("/auth/callback")
async def auth_callback(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user = token.get("userinfo")
    request.session["user"] = {"email": user["email"], "name": user["name"]}
    return RedirectResponse(url="/gradio")

def get_current_user(request: Request):
    user = request.session.get("user")
    if not user:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    return user

# Gradio 앱 정의
def analyze(text, request: gr.Request):
    return f"'{text}' 분석 완료. (사용자: {request.headers.get('x-user-email', 'unknown')})"

gradio_app = gr.Interface(fn=analyze, inputs="text", outputs="text")

# FastAPI에 Gradio를 마운트하고 auth_dependency로 보호합니다.
app = gr.mount_gradio_app(
    app,
    gradio_app,
    path="/gradio",
    auth_dependency=get_current_user,
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
