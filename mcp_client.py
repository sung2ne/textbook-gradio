import gradio as gr
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from anthropic import Anthropic
import asyncio

anthropic_client = Anthropic()

async def connect_and_chat(message: str, server_script_path: str) -> str:
    """MCP 서버에 연결하고 Claude를 통해 대화합니다."""
    server_params = StdioServerParameters(
        command="python",
        args=[server_script_path],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 사용 가능한 도구 목록 조회
            tools_response = await session.list_tools()
            tools = [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema,
                }
                for tool in tools_response.tools
            ]

            # Claude에 메시지와 도구 목록 전달
            messages = [{"role": "user", "content": message}]

            while True:
                response = anthropic_client.messages.create(
                    model="claude-opus-4-6",
                    max_tokens=4096,
                    tools=tools,
                    messages=messages,
                )

                # 도구 호출이 필요 없으면 응답 반환
                if response.stop_reason == "end_turn":
                    return response.content[0].text

                # 도구 호출 처리
                tool_results = []
                for block in response.content:
                    if block.type == "tool_use":
                        tool_result = await session.call_tool(
                            block.name,
                            arguments=block.input,
                        )
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": str(tool_result.content),
                        })

                # 도구 결과를 대화에 추가하고 계속
                messages.append({"role": "assistant", "content": response.content})
                messages.append({"role": "user", "content": tool_results})

def chat(message: str, history: list, server_path: str) -> str:
    return asyncio.run(connect_and_chat(message, server_path))

with gr.Blocks(title="MCP Client") as demo:
    gr.Markdown("## Gradio MCP Client")
    gr.Markdown("MCP 서버에 연결하여 AI와 대화합니다.")

    server_path_input = gr.Textbox(
        label="MCP 서버 스크립트 경로",
        value="mcp_sentiment_server.py",
        placeholder="server.py",
    )

    chatbot_ui = gr.ChatInterface(
        fn=chat,
        additional_inputs=[server_path_input],
        title="AI 어시스턴트",
    )

demo.launch()
