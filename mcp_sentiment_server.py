import gradio as gr

def analyze_sentiment(text: str) -> str:
    """텍스트의 감정을 분석합니다. '긍정', '부정', '중립' 중 하나를 반환합니다."""
    text_lower = text.lower()
    positive_words = ["좋", "최고", "훌륭", "멋", "행복", "기쁘", "좋아"]
    negative_words = ["나쁘", "싫", "최악", "끔찍", "슬프", "화", "짜증"]

    pos_count = sum(1 for w in positive_words if w in text)
    neg_count = sum(1 for w in negative_words if w in text)

    if pos_count > neg_count:
        return "긍정"
    elif neg_count > pos_count:
        return "부정"
    return "중립"

demo = gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(label="분석할 텍스트"),
    outputs=gr.Textbox(label="감정"),
)

demo.launch(mcp_server=True)
