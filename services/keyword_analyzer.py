import re


def analyze_keywords(resume_text, jd_text):

    resume_words = set(
        re.findall(r"\b[a-zA-Z0-9+#.]+\b", resume_text.lower())
    )

    jd_words = set(
        re.findall(r"\b[a-zA-Z0-9+#.]+\b", jd_text.lower())
    )

    matched_keywords = resume_words.intersection(jd_words)

    missing_keywords = jd_words - resume_words

    return {
        "matched_keywords": sorted(matched_keywords),
        "missing_keywords": sorted(missing_keywords)
    }