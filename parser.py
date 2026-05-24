import pdfplumber
import re

def extract_resume_data(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"

    text_lower = text.lower()
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    # Name fix
    name = ""
    for line in lines[:5]:
        if len(line.split()) <= 4 and not any(x in line.lower() for x in ["java","python","html"]):
            name = line
            break

    email = re.findall(r"\S+@\S+", text)
    phone = re.findall(r"\+?\d[\d\s\-]{8,15}", text)

    skills_keywords = ["python","java","html","css","javascript","sql","ai","ml"]
    skills = [s for s in skills_keywords if s in text_lower]

    college = next((l for l in lines if "college" in l.lower()), "")

    degree = ""
    for d in ["b.e","btech","mba"]:
        if d in text_lower:
            degree = d.upper()

    experience = text[text_lower.find("experience"):][:400] if "experience" in text_lower else ""

    summary = " ".join(lines[:3])

    return {
        "name": name,
        "email": email[0] if email else "",
        "phone": phone[0] if phone else "",
        "skills": skills,
        "college": college,
        "degree": degree,
        "experience": experience,
        "summary": summary,
        "text": text
    }