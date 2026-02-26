import requests
import base64
import re
from pathlib import Path


# =========================
# USER INPUTS (ONLY THESE)
# =========================
LLM_ENDPOINT = "https://llmfoundry.straive.com/gemini/v1beta/openai/chat/completions"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InNoaXZhbS5tYWhhamFuQGdyYW1lbmVyLmNvbSJ9.XGGPFUsqXoERuBLAdh4NGB8g-b-9MLy35VtD6dsjhU8"
IMAGE_PATH = r"assets\2_Jar_2.png"
OUTPUT_SCRIPT = "output.py"
MODEL = "gemini-3-pro-preview"
# =========================


PROMPT = """
You are a senior mechanical CAD engineer and geometric reconstruction specialist.

Your task is to analyze the provided product image and generate a fully parametric, manufacturable 3D CAD model exported as a STEP (.stp / .step) file.

CRITICAL RULES:
- Do NOT recreate the image.
- Convert visible geometry into engineering solids.
- No mesh or STL triangulation.
- Only closed BREP solids.
- Real-world manufacturable geometry only.

----------------------------------------
STEP 1 — GEOMETRY ANALYSIS
----------------------------------------
From the image:
- Identify object type
- Detect symmetry (axial / planar / none)
- Identify primitives (cylinder, cone, revolve, loft, extrude)
- Detect grooves, ribs, fillets, chamfers
- Detect hollow areas
- Detect threads if present
- Detect assembly parts

If scale is unknown:
- Infer realistic industrial dimensions
- Use proportional scaling

----------------------------------------
STEP 2 — PARAMETRIC MODEL CREATION
----------------------------------------
Create parametric variables for:
- Overall height
- Outer diameter / width
- Wall thickness
- Groove depth
- Fillet radius
- Chamfer size
- Thread pitch (if visible)

All units in millimeters.
Tolerance ±0.1 mm.

----------------------------------------
STEP 3 — ADVANCED FEATURE HANDLING
----------------------------------------
If grooves are visible:
- Model them using revolved cuts or sweeps

If threads are visible:
- Generate helical thread (not texture)
- Add clearance for mating parts

If hollow:
- Maintain minimum wall thickness 2 mm

If multi-part:
- Create separate solids
- Export as assembly STEP

----------------------------------------
STEP 4 — VALIDATION
----------------------------------------
Ensure:
- No non-manifold edges
- Fully closed solids
- Proper wall thickness
- Manufacturable geometry

----------------------------------------
STEP 5 — OUTPUT
----------------------------------------
Return ONLY:
- CadQuery / FreeCAD / OpenCascade script that generates the STEP file

Do NOT include explanation.
Do NOT describe.
Output only the CAD script. 
"""


def encode_image(path):
    p = Path(path)
    mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def extract_code(text):
    match = re.search(r"```(?:python)?(.*?)```", text, re.S)
    return match.group(1).strip() if match else text.strip()


headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": MODEL,
    "temperature": 0.1,
    "reasoning": {"effort": "high"},
    "messages": [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {
                    "type": "image_url",
                    "image_url": {"url": encode_image(IMAGE_PATH)}
                }
            ]
        }
    ]
}

response = requests.post(LLM_ENDPOINT, headers=headers, json=payload)

print(response)
content = response.json()["choices"][0]["message"]["content"]
code = extract_code(content)

Path(OUTPUT_SCRIPT).write_text(code, encoding="utf-8")

print(f"CAD script saved as: {OUTPUT_SCRIPT}")