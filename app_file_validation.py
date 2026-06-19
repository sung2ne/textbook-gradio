import gradio as gr
from PIL import Image

def process_image(image):
    if image is None:
        raise gr.Error("이미지를 업로드해주세요.")

    # PIL Image 객체로 전달됩니다.
    width, height = image.size

    if width < 100 or height < 100:
        raise gr.Error(
            f"이미지가 너무 작습니다. 최소 100x100px 이상이어야 합니다. "
            f"(현재: {width}x{height})"
        )

    if width > 4000 or height > 4000:
        gr.Warning(f"이미지가 큽니다. 처리 시간이 걸릴 수 있습니다. ({width}x{height}px)")

    result = f"이미지 크기: {width}x{height}px\n모드: {image.mode}"
    gr.Info("이미지 분석이 완료되었습니다.")
    return result

demo = gr.Interface(
    fn=process_image,
    inputs=gr.Image(type="pil", label="이미지 업로드"),
    outputs=gr.Textbox(label="분석 결과"),
)

demo.launch()
