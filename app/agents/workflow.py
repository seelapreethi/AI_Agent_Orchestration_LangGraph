import os
from langchain_community.llms import HuggingFaceHub
from langgraph.graph import StateGraph, END
from app.agents.state import AgentState

llm = HuggingFaceHub(
    repo_id="google/flan-t5-large",
    huggingfacehub_api_token=os.getenv("LLM_API_KEY"),
    task="text2text-generation",
    model_kwargs={
        "temperature": 0.7,
        "max_new_tokens": 512
    }
)


def research_agent(state: AgentState):
    prompt = f"Research the topic: {state['input']}"
    response = llm(prompt)
    return {"research": response}

def draft_agent(state: AgentState):
    prompt = f"Write a draft based on this research:\n{state['research']}"
    response = llm(prompt)
    return {"draft": response}

def review_agent(state: AgentState):
    prompt = f"Improve and finalize this draft:\n{state['draft']}"
    response = llm(prompt)
    return {"final_output": response}

def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("research", research_agent)
    workflow.add_node("draft", draft_agent)
    workflow.add_node("review", review_agent)

    workflow.set_entry_point("research")
    workflow.add_edge("research", "draft")
    workflow.add_edge("draft", "review")
    workflow.add_edge("review", END)

    return workflow.compile()
