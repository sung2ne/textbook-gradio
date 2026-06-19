import gradio as gr
import fitz
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
from openai import OpenAI

st_model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
openai_client = OpenAI()


def extract_text_from_pdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def build_index(chunks: list[str]):
    embeddings = st_model.encode(chunks)
    embeddings = np.array(embeddings, dtype=np.float32)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    return index


def search(query: str, index, chunks: list[str], top_k: int = 3) -> list[str]:
    query_vec = np.array(st_model.encode([query]), dtype=np.float32)
    distances, indices = index.search(query_vec, top_k)
    return [chunks[i] for i in indices[0]]


def rag_answer(question: str, index, chunks: list[str]) -> str:
    relevant_chunks = search(question, index, chunks, top_k=3)
    context = "\n\n".join(relevant_chunks)
    prompt = f"""다음 문서 내용을 바탕으로 질문에 답변하세요.
문서에 없는 내용은 "문서에서 찾을 수 없습니다"라고 답하세요.

문서 내용:
{context}

질문: {question}"""
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


with gr.Blocks(title="문서 QA 시스템") as demo:
    gr.Markdown("## PDF 문서 QA 시스템")

    with gr.Row():
        with gr.Column(scale=1):
            pdf_file = gr.File(label="PDF 업로드", file_types=[".pdf"])
            upload_btn = gr.Button("문서 처리하기", variant="primary")
            status_text = gr.Textbox(label="처리 상태", interactive=False)

        with gr.Column(scale=2):
            chatbot = gr.Chatbot(height=400, label="QA 챗봇", type="messages")
            question = gr.Textbox(placeholder="업로드한 문서에 대해 질문하세요...", label="질문")
            ask_btn = gr.Button("질문하기", variant="primary")

    doc_index = gr.State(None)
    doc_chunks = gr.State([])

    def process_document(pdf, progress=gr.Progress()):
        if pdf is None:
            return "PDF를 먼저 업로드해주세요.", None, []
        progress(0, desc="텍스트 추출 중...")
        text = extract_text_from_pdf(pdf.name)
        progress(0.4, desc="청크 분할 중...")
        chunks = split_text(text)
        progress(0.6, desc="임베딩 생성 중...")
        index = build_index(chunks)
        progress(1.0, desc="완료")
        return f"처리 완료: {len(chunks)}개 청크, {len(text):,}자", index, chunks

    def answer_question(question_text, history, index, chunks):
        if index is None:
            new_history = history + [{"role": "assistant", "content": "PDF를 먼저 업로드하고 처리해주세요."}]
            return new_history, ""
        answer = rag_answer(question_text, index, chunks)
        new_history = history + [
            {"role": "user", "content": question_text},
            {"role": "assistant", "content": answer},
        ]
        return new_history, ""

    upload_btn.click(
        process_document,
        inputs=[pdf_file],
        outputs=[status_text, doc_index, doc_chunks],
    )
    ask_btn.click(
        answer_question,
        inputs=[question, chatbot, doc_index, doc_chunks],
        outputs=[chatbot, question],
    )
    question.submit(
        answer_question,
        inputs=[question, chatbot, doc_index, doc_chunks],
        outputs=[chatbot, question],
    )

demo.launch()
