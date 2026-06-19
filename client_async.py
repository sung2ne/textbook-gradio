from gradio_client import Client

client = Client("http://localhost:7860")

# submit()으로 비동기 제출
job = client.submit("처리할 텍스트", api_name="/process")

# 다른 작업 수행 가능...

# 결과가 필요할 때 가져오기
result = job.result()
print(result)

# 진행 상황 실시간 확인 (Progress 사용하는 앱일 경우)
for status in job.status():
    print(f"진행률: {status.progress_data}")
