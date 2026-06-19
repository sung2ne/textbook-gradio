import gradio as gr
from transformers import pipeline

classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

def classify_image(image):
    results = classifier(image)
    return {r["label"]: r["score"] for r in results}

demo = gr.Interface(
    fn=classify_image,
    inputs=gr.Image(type="pil", label="이미지 업로드"),
    outputs=gr.Label(num_top_classes=5, label="분류 결과"),
    title="이미지 분류기",
    description="이미지를 업로드하면 1000가지 카테고리 중 가능성 높은 5개를 보여줍니다.",
    examples=[
        ["examples/cat.jpg"],
        ["examples/dog.jpg"],
        ["examples/car.jpg"],
    ],
    cache_examples=True,
)

demo.launch()
