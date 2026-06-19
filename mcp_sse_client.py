import gradio as gr
from mcp.client.sse import sse_client
from mcp import ClientSession
from anthropic import Anthropic
import asyncio

anthropic_client = Anthropic()

async def chat_with_remote_mcp(message: str, server_url: str) -> str:
    """원격 MCP 서버에 SSE로 연결합니다."""
    async with sse_client(server_url) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools_response = await session.list_tools()
            tools = [
                {
                    "name": t.name,
                    "description": t.description,
                    "input_schema": t.inputSchema,
                }
                for t in tools_response.tools
            ]

            response = anthropic_client.messages.create(
                model="claude-opus-4-6",
                max_tokens=4096,
                tools=tools,
                messages=[{"role": "user", "content": message}],
            )
            return response.content[0].text

def chat(message: str, history: list, server_url: str) -> str:
    return asyncio.run(chat_with_remote_mcp(message, server_url))

with gr.Blocks() as demo:
    server_url = gr.Textbox(
        label="MCP 서버 URL",
        value="http://localhost:7860/gradio_api/mcp/sse",
    )
    gr.ChatInterface(fn=chat, additional_inputs=[server_url])

demo.launch()
