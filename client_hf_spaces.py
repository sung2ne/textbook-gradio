from gradio_client import Client

# gradio/calculator는 HF Spaces의 username/space-name 형식
client = Client("gradio/calculator")
result = client.predict(
    4,      # 첫 번째 입력: num1
    "add",  # 두 번째 입력: operation
    5,      # 세 번째 입력: num2
    api_name="/predict",
)
print(result)  # 9
