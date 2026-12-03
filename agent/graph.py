from langgraph.graph import StateGraph, START, END

from agent.states import ResumeAgentState

from agent.nodes import analysis_node


builder = StateGraph(ResumeAgentState)

builder.add_node("analysis", analysis_node)

builder.add_edge(START, "analysis")

builder.add_edge("analysis", END)

graph = builder.compile()