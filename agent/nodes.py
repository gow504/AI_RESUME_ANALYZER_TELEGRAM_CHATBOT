from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY

from prompts.RESUME_ANALYSIS_PROMPT import RESUME_ANALYSIS_PROMPT

from agent.states import ResumeAgentState


model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=GOOGLE_API_KEY
)


def analysis_node(state: ResumeAgentState):

    prompt = f"""
    {RESUME_ANALYSIS_PROMPT}

    RESUME:

    {state['resume_text']}

    JOB DESCRIPTION:

    {state['job_description']}
    """

    response = model.invoke(prompt)

    return {
        "analysis": response.content
    }