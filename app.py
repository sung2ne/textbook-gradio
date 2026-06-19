import gradio as gr

def greet(name: str) -> str:
    return f"안녕하세요, {name}님!"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")

demo.launch(
    server_name="0.0.0.0",    # 로컬 네트워크 전체에서 접근 허용
    server_port=8080,          # 포트 8080 사용
    auth=("admin", "1234"),    # 기본 인증 설정
    share=False,               # 공개 링크 비활성화
    inbrowser=True,            # 실행 시 브라우저 자동 열기
    debug=True,                # 디버그 모드 (오류 상세 출력)
)
