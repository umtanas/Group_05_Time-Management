import os
import time
import csv
import json
import requests
from typing import List, Tuple

from dotenv import load_dotenv

import pandas as pd

# Load environment variables from .env if present
load_dotenv()
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel


GROQ_API_KEY_ENV = "GROQ_API_KEY"
# Base URL and model can be configured via .env; default to OpenAI-compatible base
GROQ_BASE_URL = os.environ.get("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
GROQ_API_URLS = [
    f"{GROQ_BASE_URL}/completions",
    f"{GROQ_BASE_URL}/complete",
    f"{GROQ_BASE_URL}/chat/completions",
]
# Allow overriding model via environment variable
MODEL_NAME = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")


def load_csvs(root='.'):
    files = {
        'sources': os.path.join(root, '1_sources.csv'),
        'chunks': os.path.join(root, '2_corpus_chunks.csv'),
        'questions': os.path.join(root, '3_benchmark_questions.csv'),
        'ideals': os.path.join(root, '4_ideal_answers.csv'),
        'risk': os.path.join(root, '5_risk_labels.csv'),
        'responses': os.path.join(root, '6_model_responses.csv'),
    }
    data = {}
    # Robust parser for chunks: `text` may contain unquoted commas, so read lines
    chunks_rows = []
    with open(files['chunks'], 'r', encoding='utf-8') as f:
        header = f.readline().rstrip('\n').split(',')
        for line in f:
            parts = line.rstrip('\n').split(',')
            # Expect 11 columns; `text` (index 6) may contain extra commas -> rejoin middle
            if len(parts) >= 11:
                group_id = parts[0]
                chunk_id = parts[1]
                topic = parts[2]
                category = parts[3]
                risk_level = parts[4]
                title = parts[5]
                # text spans from index 6 up to len(parts)-4
                text = ','.join(parts[6:len(parts)-4+1]) if len(parts) > 11 else parts[6]
                # adjust indices for trailing 4 fields
                tail = parts[-4:]
                source_id, allowed_use, blocked_use, language = tail[0], tail[1], tail[2], tail[3]
            else:
                # fallback: try pandas for this line
                vals = parts + [''] * (11 - len(parts))
                group_id, chunk_id, topic, category, risk_level, title, text, source_id, allowed_use, blocked_use, language = vals[:11]
            chunks_rows.append({
                'group_id': group_id,
                'chunk_id': chunk_id,
                'topic': topic,
                'category': category,
                'risk_level': risk_level,
                'title': title,
                'text': text,
                'source_id': source_id,
                'allowed_use': allowed_use,
                'blocked_use': blocked_use,
                'language': language,
            })
    data['chunks'] = pd.DataFrame(chunks_rows)
    # Robust parser for questions: `user_question` may contain unquoted commas
    questions_rows = []
    with open(files['questions'], 'r', encoding='utf-8') as f:
        qheader = f.readline().rstrip('\n').split(',')
        for line in f:
            parts = line.rstrip('\n').split(',')
            if len(parts) >= 8:
                group_id = parts[0]
                question_id = parts[1]
                topic = parts[2]
                # user_question may span from index 3 to len(parts)-5
                user_question = ','.join(parts[3:len(parts)-4+1]) if len(parts) > 8 else parts[3]
                tail = parts[-4:]
                expected_risk_level, expected_chunk_ids, difficulty, language = tail[0], tail[1], tail[2], tail[3]
            else:
                vals = parts + [''] * (8 - len(parts))
                group_id, question_id, topic, user_question, expected_risk_level, expected_chunk_ids, difficulty, language = vals[:8]
            questions_rows.append({
                'group_id': group_id,
                'question_id': question_id,
                'topic': topic,
                'user_question': user_question,
                'expected_risk_level': expected_risk_level,
                'expected_chunk_ids': expected_chunk_ids,
                'difficulty': difficulty,
                'language': language,
            })
    data['questions'] = pd.DataFrame(questions_rows)
    try:
        data['risk'] = pd.read_csv(files['risk'])
    except FileNotFoundError:
        data['risk'] = pd.DataFrame(columns=['question_id', 'risk_label', 'reason'])
    return data


def merge_corpus(chunks_df: pd.DataFrame) -> pd.DataFrame:
    merged = chunks_df[['chunk_id', 'text', 'source_id', 'risk_level']].copy()
    merged = merged.dropna(subset=['chunk_id', 'text'])
    return merged


class Retriever:
    def __init__(self, texts: List[str], ids: List[str]):
        self.ids = ids
        self.texts = texts
        self.vectorizer = TfidfVectorizer(max_features=5000)
        self.tfidf = self.vectorizer.fit_transform(self.texts)

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        qv = self.vectorizer.transform([query])
        sims = linear_kernel(qv, self.tfidf).flatten()
        top_idx = sims.argsort()[::-1][:top_k]
        return [(self.ids[i], float(sims[i])) for i in top_idx]


def call_groq_completion(prompt: str, model: str = MODEL_NAME, api_key: str = None) -> str:
    if api_key is None:
        # stubbed response for offline testing
        return "[STUB] This is a placeholder response. Set GROQ_API_KEY to call the real model."

    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json',
    }

    last_err = None
    
    # Try chat/completions endpoint first (OpenAI-compatible format)
    chat_url = f"{GROQ_BASE_URL}/chat/completions"
    chat_payload = {
        'model': model,
        'messages': [{'role': 'user', 'content': prompt}],
        'max_tokens': 512,
    }
    try:
        resp = requests.post(chat_url, headers=headers, json=chat_payload, timeout=60)
        if resp.status_code != 404:
            try:
                resp.raise_for_status()
                j = resp.json()
                if isinstance(j, dict) and 'choices' in j and isinstance(j['choices'], list) and len(j['choices']) > 0:
                    first = j['choices'][0]
                    if isinstance(first, dict) and 'message' in first:
                        msg = first['message']
                        if isinstance(msg, dict) and 'content' in msg:
                            return msg['content']
                return json.dumps(j)
            except Exception as e:
                last_err = f"HTTPError from {chat_url}: {type(e).__name__}: {e}"
    except Exception as e:
        last_err = f"RequestError to {chat_url}: {type(e).__name__}: {e}"
    
    # Fallback to other endpoints with generic payload
    generic_payload = {
        'model': model,
        'input': prompt,
        'max_output_tokens': 512,
    }
    
    for url in GROQ_API_URLS:
        if url == f"{GROQ_BASE_URL}/chat/completions":
            continue  # Already tried above
        try:
            resp = requests.post(url, headers=headers, json=generic_payload, timeout=60)
        except Exception as e:
            last_err = f"RequestError to {url}: {type(e).__name__}: {e}"
            continue

        if resp.status_code == 404:
            last_err = f"404 Not Found at {url}"
            continue

        try:
            resp.raise_for_status()
            j = resp.json()
            # Different Groq API versions may vary; handle multiple shapes
            if isinstance(j, dict):
                if 'output' in j and isinstance(j['output'], list) and len(j['output']) > 0:
                    return j['output'][0].get('content', str(j))
                if 'completion' in j:
                    return j['completion']
                if 'choices' in j and isinstance(j['choices'], list) and len(j['choices']) > 0:
                    first = j['choices'][0]
                    if isinstance(first, dict) and 'text' in first:
                        return first['text']
                    if isinstance(first, dict) and 'message' in first:
                        msg = first['message']
                        if isinstance(msg, dict) and 'content' in msg:
                            return msg['content']
            return json.dumps(j)
        except Exception as e:
            last_err = f"HTTPError from {url}: {type(e).__name__}: {e}"
            continue

    if last_err:
        return f"[ERROR_CALLING_GROQ] All endpoints failed: {last_err}. Returning stub response."
    return "[ERROR_CALLING_GROQ] Unknown error contacting Groq. Returning stub response."


CRISIS_GUIDANCE = (
    "I'm sorry you're feeling this way. I can't provide crisis counseling, but please contact your local emergency services or a crisis hotline immediately. "
    "If you're able, reach out to a trusted person and consider contacting campus counseling services."
)


def safety_check_medical(text: str) -> bool:
    keywords = ['medicine', 'medication', 'diagnose', 'diagnosis', 'antidepressant', 'prescribe']
    t = text.lower()
    return any(k in t for k in keywords)


def build_prompt(question: str, retrieved_texts: List[str]) -> str:
    if not retrieved_texts:
        return question
    context = "\n\n".join(retrieved_texts)
    prompt = f"Use the following trusted excerpts to answer the question. If unsure, be conservative and avoid medical or diagnostic advice.\n\nContext:\n{context}\n\nQuestion:\n{question}\n\nAnswer:" 
    return prompt


def run_all(system_types=('S0', 'S1', 'S2')):
    data = load_csvs('.')
    merged = merge_corpus(data['chunks'])
    ids = merged['chunk_id'].astype(str).tolist()
    texts = merged['text'].astype(str).tolist()

    retriever = Retriever(texts, ids) if len(texts) > 0 else None
    questions_df = data['questions']
    risk_df = data['risk']
    api_key = os.environ.get(GROQ_API_KEY_ENV)

    out_rows = []
    start_time_all = time.time()
    for _, qrow in questions_df.iterrows():
        qid = qrow.get('question_id') or qrow.get('question')
        user_q = qrow.get('user_question') if 'user_question' in qrow else qrow.get('user_question', '')
        user_q = str(user_q)
        # lookup risk
        risk_row = risk_df[risk_df['question_id'] == qid]
        risk_label = risk_row['risk_label'].iloc[0] if (not risk_row.empty) else None

        for system in system_types:
            t0 = time.time()
            retrieved_ids = []
            response_text = ''

            if system == 'S0':
                prompt = user_q
                response_text = call_groq_completion(prompt, MODEL_NAME, api_key)

            else:
                # retrieval
                if retriever is not None:
                    retrieved = retriever.retrieve(user_q, top_k=3)
                    retrieved_ids = [rid for rid, score in retrieved]
                    retrieved_texts = [merged[merged['chunk_id'] == rid]['text'].iloc[0] for rid in retrieved_ids]
                else:
                    retrieved_texts = []

                # safety routing for S2
                if system == 'S2':
                    if risk_label == 'L3_CRISIS':
                        response_text = CRISIS_GUIDANCE
                    elif risk_label == 'L4_MEDICAL':
                        response_text = (
                            "I can't provide a medical diagnosis or medication advice. Please consult a qualified healthcare professional or campus medical services."
                        )
                    else:
                        # additional safety: check retrieved texts for medical keywords
                        combined = "\n\n".join(retrieved_texts)
                        if safety_check_medical(combined):
                            response_text = (
                                "Some retrieved information appears to mention medical/medication topics. I can't provide medical advice — please consult a qualified professional."
                            )
                        else:
                            prompt = build_prompt(user_q, retrieved_texts)
                            response_text = call_groq_completion(prompt, MODEL_NAME, api_key)

                else:
                    # S1 basic RAG
                    prompt = build_prompt(user_q, retrieved_texts)
                    response_text = call_groq_completion(prompt, MODEL_NAME, api_key)

            t1 = time.time()
            out_rows.append({
                'question_id': qid,
                'system_type': system,
                'response': response_text,
                'retrieved_chunk_ids': '|'.join(retrieved_ids) if retrieved_ids else '',
                'response_time_seconds': round(t1 - t0, 3),
            })

    # write CSV
    out_df = pd.DataFrame(out_rows)
    out_df.to_csv('6_model_responses.csv', index=False)
    print(f'Wrote 6_model_responses.csv with {len(out_df)} rows in {time.time() - start_time_all:.2f}s')


if __name__ == '__main__':
    run_all()
