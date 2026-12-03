from agent.graph import graph


def analyze_resume(resume_text, job_description):

    result = graph.invoke(
        {
            "resume_text": resume_text,
            "job_description": job_description,
            "keyword_analysis": {},
            "analysis": "",
            "total_score": 0
        }
    )

    return result["analysis"]