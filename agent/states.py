from typing import TypedDict


class ResumeAgentState(TypedDict):

    resume_text: str

    job_description: str

    keyword_analysis: dict

    analysis: str

    total_score: int