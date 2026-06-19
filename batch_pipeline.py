from gradio_client import Client
import csv
import time

client = Client("http://localhost:7860")

# 처리할 텍스트 목록
texts = [
    "오늘 날씨가 정말 좋네요.",
    "프로젝트가 실패했습니다.",
    "새 카페가 생겼는데 커피가 맛있어요.",
]

results = []
for i, text in enumerate(texts):
    print(f"처리 중... ({i + 1}/{len(texts)})")
    result = client.predict(text, api_name="/predict")
    results.append({"text": text, "result": result})
    time.sleep(0.5)  # 서버 부하 방지

# CSV로 저장
with open("results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "result"])
    writer.writeheader()
    writer.writerows(results)

print("완료! results.csv 저장됨.")
