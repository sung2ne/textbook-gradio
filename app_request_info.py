import gradio as gr

def greet(name, request: gr.Request):
    username = request.username
    return f"안녕하세요, {name}님! (로그인 사용자: {username})"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch(auth=[("admin", "secret"), ("guest", "guest")])
