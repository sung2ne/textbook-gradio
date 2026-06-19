import gradio as gr
import matplotlib.pyplot as plt
import numpy as np

def draw_chart(amplitude: float, frequency: float):
    fig, ax = plt.subplots()
    x = np.linspace(0, 2 * np.pi, 500)
    y = amplitude * np.sin(frequency * x)
    ax.plot(x, y)
    ax.set_title(f"진폭={amplitude}, 주파수={frequency}")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    return fig

demo = gr.Interface(
    fn=draw_chart,
    inputs=[
        gr.Slider(label="진폭", minimum=0.1, maximum=5.0, value=1.0, step=0.1),
        gr.Slider(label="주파수", minimum=1, maximum=10, value=1, step=1),
    ],
    outputs=gr.Plot(label="사인 함수 그래프"),
)
demo.launch()
