import gradio as gr
import os

# 실제 서비스에서는 데이터베이스나 환경변수에서 불러옵니다.
VALID_USERS = {
    "admin": os.getenv("ADMIN_PASSWORD", "changeme"),
    "user1": os.getenv("USER1_PASSWORD", "pass1"),
}

def check_auth(username, password):
    if username in VALID_USERS:
        return VALID_USERS[username] == password
    return False

def greet(name):
    return f"안녕하세요, {name}님!"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch(auth=check_auth)
