def normalize_skill(skill):
    return skill.strip().lower()


def expand_skills(skills):
    """
    Expand skills with synonyms
    """
    synonym_map = {
        "ml": "machine learning",
        "machine learning": "machine learning",
        "ai": "artificial intelligence",
        "artificial intelligence": "artificial intelligence",
        "js": "javascript",
        "reactjs": "react",
        "nodejs": "node",
    }

    expanded = set()

    for skill in skills:
        skill = normalize_skill(skill)

        if skill in synonym_map:
            expanded.add(synonym_map[skill])
        expanded.add(skill)

    return expanded


def match_skills(data, job_role):
    # 🔹 Job role skill database (expanded)
    job_skills_map = {
        "data scientist": [
            "python", "machine learning", "sql", "pandas", "numpy"
        ],
        "web developer": [
            "html", "css", "javascript", "react", "node"
        ],
        "ai engineer": [
            "python", "machine learning", "deep learning", "nlp", "tensorflow"
        ],
        "software engineer": [
            "java", "python", "c++", "data structures", "algorithms"
        ]
    }

    # Normalize job role
    job_role = job_role.strip().lower()

    required_skills = job_skills_map.get(job_role, [])

    if not required_skills:
        return 0, [], []

    # 🔹 Normalize & expand user skills
    user_skills = expand_skills(data.get("skills", []))

    required_skills_normalized = [normalize_skill(s) for s in required_skills]

    # 🔹 Matching logic (supports partial match)
    matched = []
    missing = []

    for req in required_skills_normalized:
        found = False
        for user_skill in user_skills:
            if req in user_skill or user_skill in req:
                found = True
                matched.append(req)
                break

        if not found:
            missing.append(req)

    # 🔹 Score calculation
    score = int((len(matched) / len(required_skills_normalized)) * 100)

    return score, matched, missing