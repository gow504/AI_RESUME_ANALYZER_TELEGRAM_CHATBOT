def calculate_total_score(scores):

    categories = {
        "skills_match": 25,
        "keyword_match": 20,
        "projects_experience": 20,
        "resume_structure": 15,
        "achievements": 10,
        "education": 10
    }

    total = 0

    for category, maximum in categories.items():

        score = scores.get(category, 0)

        score = max(0, min(score, maximum))

        total += score

    return total