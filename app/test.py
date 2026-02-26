import requests
import json
import base64
from pathlib import Path

# ========= ONLY THESE =========
LLM_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InNoaXZhbS5tYWhhamFuQGdyYW1lbmVyLmNvbSJ9.XGGPFUsqXoERuBLAdh4NGB8g-b-9MLy35VtD6dsjhU8"
IMAGE_PATH = r"C:\Users\e430584\Desktop\Projects\2d to 3D for EST\App\v5 - Copy (2)\imageproject1 - Copy\assets\2_Jar_2.png"
# ==============================

url = "https://llmfoundry.straive.com/gemini/v1beta/openai/chat/completions"

headers = {
    "Authorization": f"Bearer {LLM_TOKEN}",
    "Content-Type": "application/json"
}

def encode_image(path):
    p = Path(path)
    mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

prompt = """
You are a senior mechanical CAD engineer.
Analyze the product image and generate a parametric CadQuery script.
Return only Python code.
No explanation.
"""

payload = {
    "model": "gemini-3-pro-preview",
    "temperature": 0.1,
    "max_tokens": 4096,
    "messages": [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": encode_image(IMAGE_PATH)
                    }
                }
            ]
        }
    ]
}

response = requests.post(url, headers=headers, json=payload)

print("STATUS:", response.status_code)

try:
    data = response.json()
except:
    print("Non-JSON response:")
    print(response.text)
    exit()

if response.status_code != 200:
    print("API ERROR:")
    print(json.dumps(data, indent=2))
    exit()

print("\n=== MODEL OUTPUT ===\n")
print(data["choices"][0]["message"]["content"])