import requests
from sentence_transformers import SentenceTransformer
from name_matching.name_search import get_name_in_db
import json

LLM_BASE_URL = "https://mkp-api.fptcloud.com/v1"
LLM_MODEL = "gpt-oss-20b"
LLM_API_KEY = "sk-XQYIX_QSeL2WbSX_hoyJjw"


def call_llm(system_prompt: str, user_prompt: str):

    url = f"{LLM_BASE_URL.rstrip('/')}/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LLM_API_KEY}",
    }
    
    payload = {
        "model": LLM_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0,
        "max_tokens": 1024,
        "top_p": 1,
    }

    r = requests.post(url, headers=headers, json=payload, timeout=120)
    r.raise_for_status()
    resp = r.json()
    return resp



# print(get_name_in_db(company_names[0], "party_name"))