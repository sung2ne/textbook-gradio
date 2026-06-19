import gradio as gr
import json
import os
from datetime import datetime

class JSONFlaggingCallback(gr.FlaggingCallback):
    """Flag 데이터를 JSON 파일로 저장하는 콜백."""

    def __init__(self, flagging_dir: str = "flagged_json"):
        self.flagging_dir = flagging_dir

    def setup(self, components, flagging_dir):
        self.components = components
        os.makedirs(self.flagging_dir, exist_ok=True)

    def flag(self, flag_data, flag_option=None, username=None):
        record = {
            "timestamp": datetime.now().isoformat(),
            "username": username,
            "flag_option": flag_option,
            "data": flag_data,
        }
        filename = f"{self.flagging_dir}/{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
        print(f"Flag 저장됨: {filename}")

def classify(text):
    # 간단한 분류 시뮬레이션
    if len(text) > 10:
        return "긴 텍스트"
    return "짧은 텍스트"

demo = gr.Interface(
    fn=classify,
    inputs=gr.Textbox(label="텍스트"),
    outputs=gr.Textbox(label="분류 결과"),
    flagging_callback=JSONFlaggingCallback(),
    flagging_options=["잘못된 분류", "오탈자", "기타"],
)

demo.launch()
