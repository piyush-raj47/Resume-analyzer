import re


def calculate_ats_score(text):

    score = 0
    breakdown = {}

    text_lower = text.lower()

    # ----------------------------
    # Email
    # ----------------------------

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        score += 5
        breakdown["Email"] = 5
    else:
        breakdown["Email"] = 0

    # ----------------------------
    # Phone
    # ----------------------------

    if re.search(r"\+?\d[\d\s\-]{8,15}", text):
        score += 5
        breakdown["Phone"] = 5
    else:
        breakdown["Phone"] = 0

    # ----------------------------
    # Education
    # ----------------------------

    education_keywords = [
        "education",
        "bachelor",
        "master",
        "b.tech",
        "btech",
        "college",
        "university"
    ]

    if any(word in text_lower for word in education_keywords):
        score += 15
        breakdown["Education"] = 15
    else:
        breakdown["Education"] = 0

    # ----------------------------
    # Skills
    # ----------------------------

    skills_keywords = [
        "python",
        "java",
        "c++",
        "javascript",
        "react",
        "html",
        "css",
        "sql",
        "machine learning",
        "flask"
    ]

    found_skills = sum(
        1 for skill in skills_keywords
        if skill in text_lower
    )

    skills_score = min(found_skills * 2, 15)

    score += skills_score

    breakdown["Skills"] = skills_score

    # ----------------------------
    # Experience
    # ----------------------------

    experience_keywords = [
        "experience",
        "intern",
        "worked",
        "developer",
        "engineer",
        "company"
    ]

    if any(word in text_lower for word in experience_keywords):
        score += 20
        breakdown["Experience"] = 20
    else:
        breakdown["Experience"] = 0

    # ----------------------------
    # Projects
    # ----------------------------

    if "project" in text_lower or "projects" in text_lower:
        score += 15
        breakdown["Projects"] = 15
    else:
        breakdown["Projects"] = 0

    # ----------------------------
    # Resume Length
    # ----------------------------

    words = len(text.split())

    if 250 <= words <= 900:
        score += 10
        breakdown["Length"] = 10
    elif words > 150:
        score += 5
        breakdown["Length"] = 5
    else:
        breakdown["Length"] = 0

    # ----------------------------
    # Bullet Points
    # ----------------------------

    bullets = text.count("•") + text.count("-")

    if bullets >= 5:
        score += 10
        breakdown["Bullet Points"] = 10
    elif bullets >= 2:
        score += 5
        breakdown["Bullet Points"] = 5
    else:
        breakdown["Bullet Points"] = 0

    # ----------------------------
    # Action Verbs
    # ----------------------------

    action_verbs = [
        "developed",
        "created",
        "built",
        "implemented",
        "designed",
        "optimized",
        "managed",
        "led"
    ]

    found = sum(
        1 for verb in action_verbs
        if verb in text_lower
    )

    if found >= 4:
        score += 10
        breakdown["Action Verbs"] = 10
    elif found >= 2:
        score += 5
        breakdown["Action Verbs"] = 5
    else:
        breakdown["Action Verbs"] = 0

    # ----------------------------
    # Formatting
    # ----------------------------

    formatting_keywords = [
        "summary",
        "skills",
        "education",
        "experience"
    ]

    found_sections = sum(
        1 for section in formatting_keywords
        if section in text_lower
    )

    if found_sections >= 4:
        score += 10
        breakdown["Formatting"] = 10
    elif found_sections >= 2:
        score += 5
        breakdown["Formatting"] = 5
    else:
        breakdown["Formatting"] = 0

    # Ensure score stays between 0 and 100
    score = min(score, 100)

    return {
        "score": score,
        "breakdown": breakdown
    }