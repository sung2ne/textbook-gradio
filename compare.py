import gradio as gr
from transformers import pipeline

models = {
    "ViT (Google)": pipeline("image-classification", model="google/vit-base-patch16-224"),
    "ResNet-50": pipeline("image-classification", model="microsoft/resnet-50"),
}

def compare_models(image, model_name):
    classifier = models[model_name]
    results = classifier(image)
    return {r["label"]: r["score"] for r in results[:5]}

with gr.Blocks(title="모델 비교") as demo:
    gr.Markdown("## 이미지 분류 모델 비교")

    with gr.Row():
        image_input = gr.Image(type="pil", label="이미지")

    with gr.Row():
        with gr.Column():
            model1_select = gr.Dropdown(list(models.keys()), value="ViT (Google)", label="모델 1")
            result1 = gr.Label(num_top_classes=5, label="결과 1")
        with gr.Column():
            model2_select = gr.Dropdown(list(models.keys()), value="ResNet-50", label="모델 2")
            result2 = gr.Label(num_top_classes=5, label="결과 2")

    compare_btn = gr.Button("비교하기", variant="primary")
    compare_btn.click(
        fn=compare_models,
        inputs=[image_input, model1_select],
        outputs=result1,
    )
    compare_btn.click(
        fn=compare_models,
        inputs=[image_input, model2_select],
        outputs=result2,
    )

demo.launch()
