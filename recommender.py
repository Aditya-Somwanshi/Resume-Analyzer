def get_recommendations(data, required_skills):
    suggestions = []

    # Normalize skills
    user_skills = [s.strip().lower() for s in data.get("skills", [])]

    # 🔹 1. Missing Skills (Core AI Logic)
    missing_skills = []
    for skill in required_skills:
        if skill.lower() not in user_skills:
            missing_skills.append(skill)

    if missing_skills:
        suggestions.append(
            "Improve technical skills: " + ", ".join(missing_skills)
        )

    # 🔹 2. Basic Resume Checks
    if not data.get("email"):
        suggestions.append("Add a professional email in resume")

    if not data.get("phone"):
        suggestions.append("Add a contact number")

    # 🔹 3. Resume Quality Suggestions (IMPORTANT FOR VIVA)
    if len(user_skills) < 5:
        suggestions.append("Add more relevant technical skills")

    if "project" not in user_skills:
        suggestions.append("Include project experience section")

    if "internship" not in user_skills:
        suggestions.append("Add internship or practical experience")

    # 🔹 4. Role-specific Suggestions
    if required_skills:
        suggestions.append(
            f"Focus on skills required for {', '.join(required_skills)} roles"
        )

    # 🔹 5. Final fallback
    if not suggestions:
        suggestions.append("Profile looks good. Ready for submission!")

    return suggestions