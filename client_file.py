from gradio_client import Client, handle_file

client = Client("http://localhost:7860")

# 로컬 파일 업로드
result = client.predict(
    handle_file("input_image.jpg"),  # 로컬 파일 경로
    api_name="/classify",
)
print(result)

# URL로 파일 전달도 가능
result = client.predict(
    handle_file("https://example.com/image.jpg"),
    api_name="/classify",
)
