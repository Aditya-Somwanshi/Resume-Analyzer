import pdfplumber
import json
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text


def parse_resume_with_ai(pdf_path):
    text = extract_text(pdf_path)

    prompt = f"""
Extract structured data from this resume.

Return ONLY JSON:
{{
"name": "",
"email": "",
"phone": "",
"skills": [],
"projects": [],
"experience_details": [],
"achievements": [],
"strengths": [],
"summary": ""
}}

Resume:
{text}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        try:
            return json.loads(content)
        except:
            return {}

    except:
        return {}