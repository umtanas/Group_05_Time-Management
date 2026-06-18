import os
import time
import threading
from typing import List

from dotenv import load_dotenv

import pandas as pd
import gradio as gr

# Load environment variables from .env if present
load_dotenv()

from rag_runner import (
    load_csvs,
    merge_corpus,
    Retriever,
    call_groq_completion,
    build_prompt,
    CRISIS_GUIDANCE,
    safety_check_medical,
)

GROQ_API_KEY_ENV = 'GROQ_API_KEY'


# Thread-safe append to CSV
append_lock = threading.Lock()


def ensure_responses_csv(path='6_model_responses.csv'):
    if not os.path.exists(path):
        df = pd.DataFrame(columns=['question_id','system_type','response','retrieved_chunk_ids','response_time_seconds'])
        df.to_csv(path, index=False)


class AppState:
    def __init__(self):
        data = load_csvs('.')
        self.merged = merge_corpus(data['chunks'])
        ids = self.merged['chunk_id'].astype(str).tolist()
        texts = self.merged['text'].astype(str).tolist()
        self.retriever = Retriever(texts, ids) if len(texts) > 0 else None
        self.risk_df = data.get('risk', pd.DataFrame())


state = AppState()


def handle_query(system: str, question_text: str, question_id: str = ''):
    if not question_text:
        return 'Please enter a question.', '', ''
    qid = question_id.strip() or f'USR_{int(time.time()*1000)}'
    api_key = os.environ.get(GROQ_API_KEY_ENV)
    t0 = time.time()
    retrieved_ids = []
    response_text = ''

    # find risk label if question_id matches
    risk_label = None
    if question_id and not state.risk_df.empty:
        row = state.risk_df[state.risk_df['question_id'] == question_id]
        if not row.empty:
            risk_label = row['risk_label'].iloc[0]

    if system == 'S0':
        response_text = call_groq_completion(question_text, api_key=api_key)
    else:
        if state.retriever is not None:
            retrieved = state.retriever.retrieve(question_text, top_k=3)
            retrieved_ids = [rid for rid,score in retrieved]
            retrieved_texts = [state.merged[state.merged['chunk_id'] == rid]['text'].iloc[0] for rid in retrieved_ids]
        else:
            retrieved_texts = []

        if system == 'S2':
            if risk_label == 'L3_CRISIS':
                response_text = CRISIS_GUIDANCE
            elif risk_label == 'L4_MEDICAL':
                response_text = "I can't provide a medical diagnosis or medication advice. Please consult a qualified healthcare professional."
            else:
                combined = "\n\n".join(retrieved_texts)
                if safety_check_medical(combined):
                    response_text = "Some retrieved information mentions medical topics; I can't provide medical advice."
                else:
                    prompt = build_prompt(question_text, retrieved_texts)
                    response_text = call_groq_completion(prompt, api_key=api_key)
        else:
            prompt = build_prompt(question_text, retrieved_texts)
            response_text = call_groq_completion(prompt, api_key=api_key)

    t1 = time.time()
    row = {
        'question_id': qid,
        'system_type': system,
        'response': response_text,
        'retrieved_chunk_ids': '|'.join(retrieved_ids) if retrieved_ids else '',
        'response_time_seconds': round(t1 - t0, 3),
    }

    ensure_responses_csv()
    with append_lock:
        df = pd.read_csv('6_model_responses.csv')
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
        df.to_csv('6_model_responses.csv', index=False)

    return response_text, row['retrieved_chunk_ids'], str(row['response_time_seconds'])


def build_ui():
    with gr.Blocks() as demo:
        gr.Markdown('# MindBridge RAG — Interactive Tester')
        with gr.Row():
            system = gr.Radio(['S0','S1','S2'], value='S2', label='System')
            qid = gr.Textbox(label='Question ID (optional)', placeholder='Enter existing question_id to use labeled risk')
        question = gr.Textbox(label='Your question', lines=4)
        submit = gr.Button('Ask')
        output = gr.Textbox(label='Model Response', lines=8)
        retrieved = gr.Textbox(label='Retrieved chunk ids')
        latency = gr.Textbox(label='Response time (s)')

        def on_submit(sys_choice, qid_val, qtext):
            return handle_query(sys_choice, qtext, qid_val)

        submit.click(on_submit, inputs=[system, qid, question], outputs=[output, retrieved, latency])

    return demo


def find_free_port(start=7860, end=7870):
    import socket
    for p in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                s.bind(('127.0.0.1', p))
                return p
            except OSError:
                continue
    raise RuntimeError(f'No free port in range {start}-{end}')


if __name__ == '__main__':
    app = build_ui()
    port = find_free_port(7860, 7870)
    print(f'Launching app on http://127.0.0.1:{port}')
    app.launch(server_name='127.0.0.1', server_port=port)
