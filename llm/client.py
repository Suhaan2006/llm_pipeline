import requests
import json
from config import OPENAI_API_KEY, MODEL

def call_llm(prompt):
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Return ONLY valid JSON."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=body, timeout=15)

    if response.status_code != 200:
        raise RuntimeError(f"API Error: {response.text}")

    return response.json()["choices"][0]["message"]["content"]