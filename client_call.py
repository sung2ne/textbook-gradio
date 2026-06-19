from gradio_client import Client

client = Client("http://localhost:7860")
result = client.predict("홍길동", api_name="/predict")
print(result)  # 안녕하세요, 홍길동님!
