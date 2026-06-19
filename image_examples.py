import gradio as gr
from PIL import Image, ImageFilter

def blur(img):
    return img.filter(ImageFilter.GaussianBlur(radius=3))

demo = gr.Interface(
    fn=blur,
    inputs=gr.Image(type="pil", label="원본 이미지"),
    outputs=gr.Image(label="블러 처리"),
    examples=[
        ["examples/cat.jpg"],
        ["examples/dog.jpg"],
    ],
    cache_examples=True,
)
demo.launch()
