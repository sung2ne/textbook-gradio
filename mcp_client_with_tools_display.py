import gradio as gr
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from anthropic import Anthropic
import asyncio
import json

anthropic_client = Anthropic()

async def get_tools_list(server_script_path: str) -> str:
    """서버에서 도구 목록을 가져옵니다."""
    server_params = StdioServerParameters(
        command="python",
        args=[server_script_path],
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools_response = await session.list_tools()
            tools_info = []
            for tool in tools_response.tools:
                tools_info.append(f"**{tool.name}**: {tool.description}")
            return "\n".join(tools_info) if tools_info else "도구 없음"

def load_tools(server_path: str) -> str:
    return asyncio.run(get_tools_list(server_path))

async def chat_with_tools(message: str, server_script_path: str) -> str:
    server_params = StdioServerParameters(
        command="python",
        args=[server_script_path],
    )
    async with stdio_client(server_params) as (read, write):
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

            messages = [{"role": "user", "content": message}]
            response = anthropic_client.messages.create(
                model="claude-opus-4-6",
                max_tokens=4096,
                tools=tools,
                messages=messages,
            )

            if response.stop_reason == "end_turn":
                return response.content[0].text

            # 도구 사용 결과 포함
            result_parts = []
            for block in response.content:
                if hasattr(block, "text"):
                    result_parts.append(block.text)
                elif block.type == "tool_use":
                    tool_result = await session.call_tool(
                        block.name, arguments=block.input
                    )
                    result_parts.append(
                        f"[도구 호출: {block.name}]\n결과: {tool_result.content}"
                    )
            return "\n".join(result_parts)

def chat(message: str, history: list, server_path: str) -> str:
    return asyncio.run(chat_with_tools(message, server_path))

with gr.Blocks(title="MCP Client") as demo:
    gr.Markdown("## MCP Client")

    with gr.Row():
        with gr.Column(scale=1):
            server_path = gr.Textbox(
                label="서버 스크립트 경로",
                value="mcp_sentiment_server.py",
            )
            load_btn = gr.Button("도구 목록 불러오기")
            tools_display = gr.Markdown(label="사용 가능한 도구")
            load_btn.click(fn=load_tools, inputs=server_path, outputs=tools_display)

        with gr.Column(scale=2):
            gr.ChatInterface(
                fn=chat,
                additional_inputs=[server_path],
            )

demo.launch()
