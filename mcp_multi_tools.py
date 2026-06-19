import gradio as gr

def count_words(text: str) -> int:
    """텍스트의 단어 수를 세어 반환합니다."""
    return len(text.split())

def summarize(text: str, max_sentences: int = 3) -> str:
    """
    긴 텍스트를 요약합니다.

    Args:
        text: 요약할 원본 텍스트.
        max_sentences: 요약문의 최대 문장 수.
    """
    sentences = text.split(".")
    return ". ".join(sentences[:max_sentences]) + "."

def detect_language(text: str) -> str:
    """텍스트의 언어를 감지합니다. '한국어', '영어', '일본어' 등을 반환합니다."""
    # 한글 포함 여부로 간단히 판단
    if any("\uAC00" <= c <= "\uD7A3" for c in text):
        return "한국어"
    return "영어"

with gr.Blocks(title="텍스트 도구 모음") as demo:
    gr.Markdown("## 텍스트 분석 도구")

    with gr.Tab("단어 수"):
        gr.Interface(fn=count_words, inputs="text", outputs=gr.Number())

    with gr.Tab("요약"):
        gr.Interface(
            fn=summarize,
            inputs=["text", gr.Slider(1, 10, value=3)],
            outputs="text",
        )

    with gr.Tab("언어 감지"):
        gr.Interface(fn=detect_language, inputs="text", outputs="text")

demo.launch(mcp_server=True)
