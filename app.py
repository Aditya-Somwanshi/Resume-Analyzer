from flask import Flask, render_template, request, send_file
import os
from werkzeug.utils import secure_filename

from parser import extract_resume_data
from ai_resume_parser import parse_resume_with_ai

from matcher import match_skills
from recommender import get_recommendations
from docket_generator import generate_docket
from summary_generator import generate_summary

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

latest_file = ""
summary_file = ""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    global latest_file, summary_file

    try:
        # -------- FORM DATA --------
        form_data = {
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "college": request.form.get("college"),
            "degree": request.form.get("degree"),
            "skills": request.form.get("skills"),

            "dob": request.form.get("dob"),
            "category": request.form.get("category"),
            "qualification": request.form.get("qualification"),
            "passing": request.form.get("passing"),
            "salary": request.form.get("salary"),

            "fe_cgpa": request.form.get("fe_cgpa"),
            "se_cgpa": request.form.get("se_cgpa"),
            "te_cgpa": request.form.get("te_cgpa"),
            "be_cgpa": request.form.get("be_cgpa"),

            "tech_exp": request.form.get("tech_exp"),
            "ind_exp": request.form.get("ind_exp"),
            "total_exp": request.form.get("total_exp"),

            "candidate_type": request.form.get("candidate_type"),

            "relation": request.form.get("relation")
        }

        # -------- EXPERIENCE LOGIC --------
        if form_data["candidate_type"] == "fresher":
            form_data["tech_exp"] = "0"
            form_data["ind_exp"] = "0"
            form_data["total_exp"] = "0"
            form_data["salary"] = "N/A"

        file = request.files.get("resume")

        if not file or file.filename == "":
            return "❌ Please upload a resume"

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        # -------- HYBRID PARSER --------
        try:
            resume_data = parse_resume_with_ai(filepath)
            if not resume_data or not resume_data.get("skills"):
                resume_data = extract_resume_data(filepath)
        except:
            resume_data = extract_resume_data(filepath)

        # -------- SKILLS MERGE --------
        form_skills = form_data["skills"].split(",") if form_data["skills"] else []
        form_skills = [s.strip().lower() for s in form_skills]

        resume_skills = [s.strip().lower() for s in resume_data.get("skills", [])]

        # -------- FINAL DATA --------
        data = {
            "name": resume_data.get("name") or form_data["name"],
            "email": resume_data.get("email") or form_data["email"],
            "phone": resume_data.get("phone") or form_data["phone"],
            "college": form_data["college"],
            "degree": form_data["degree"],

            "skills": list(set(resume_skills + form_skills)),
            "projects": resume_data.get("projects", []),
            "experience_details": resume_data.get("experience_details", []),
            "achievements": resume_data.get("achievements", []),
            "strengths": resume_data.get("strengths", []),

            "summary": resume_data.get("summary"),

            "candidate_type": form_data["candidate_type"],
            "total_exp": form_data["total_exp"],

            "dob": form_data["dob"],
            "category": form_data["category"],
            "qualification": form_data["qualification"],
            "passing": form_data["passing"],
            "salary": form_data["salary"],

            "fe_cgpa": form_data["fe_cgpa"],
            "se_cgpa": form_data["se_cgpa"],
            "te_cgpa": form_data["te_cgpa"],
            "be_cgpa": form_data["be_cgpa"],

            "relation": form_data["relation"]
        }

        # -------- GENERATE FILES --------
        latest_file = generate_docket(data)
        summary_file = generate_summary(data)

        summary_text = f"""
Candidate Name: {data.get('name')}

This candidate has a background in {data.get('degree')} from {data.get('college')}.
They possess skills in {', '.join(data.get('skills', []))}.

Experience Level: {data.get('candidate_type').capitalize()}
Total Experience: {data.get('total_exp')} years

The candidate demonstrates strong potential and is suitable for technical roles.
"""

        return render_template("result.html", summary_text=summary_text)

    except Exception as e:
        return f"Error: {str(e)}"


@app.route("/download")
def download():
    if latest_file:
        return send_file(latest_file, as_attachment=True)
    return "❌ File not found"


@app.route("/download_summary")
def download_summary():
    if summary_file:
        return send_file(summary_file, as_attachment=True)
    return "❌ Summary not found"


if __name__ == "__main__":
    app.run(debug=True)