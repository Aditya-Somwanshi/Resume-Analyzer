from docx import Document
import os

def generate_summary(data):
    doc = Document()

    def safe(val):
        return val if val else "N/A"

    doc.add_heading("CV SUMMARY", 0)

    # -------- PROFESSIONAL SUMMARY --------
    doc.add_heading("Professional Overview", 1)

    name = safe(data.get("name"))
    skills = ", ".join(data.get("skills", [])) or "technical skills"
    experience = data.get("total_exp") or "0"
    candidate_type = data.get("candidate_type", "fresher")
    education = safe(data.get("degree"))

    if candidate_type == "fresher":
        summary_para = f"""
{name} is a motivated fresher with a strong academic background in {education}. 
Skilled in {skills}, the candidate is eager to apply knowledge in real-world environments and grow professionally.
"""
    else:
        summary_para = f"""
{name} is an experienced professional with {experience} years of experience. 
Expert in {skills}, the candidate brings strong problem-solving skills and practical knowledge.
"""

    doc.add_paragraph(summary_para.strip())

    # -------- SKILLS --------
    doc.add_heading("Technical Skills", 1)
    for s in data.get("skills", []):
        doc.add_paragraph(s, style='List Bullet')

    os.makedirs("outputs", exist_ok=True)

    filename = safe(data.get("name")).replace(" ", "_")
    path = f"outputs/{filename}_summary.docx"

    doc.save(path)
    return path