#!/usr/bin/env python3
from typing import Dict, List, Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

class ReflectionState(TypedDict):
    task: str
    attempts: List[str] 
    reviews: List[str]
    iteration: int
    result: str

llm = ChatOpenAI(model="gpt-4o", temperature=0.0)
critic = ChatOpenAI(model="gpt-4o", temperature=0.0)


def reflection_act(state: ReflectionState) -> Dict:
    iteration = state.get("iteration", 0)
    task = state.get("task", "")
    prompt = f"Task: {task}\n\nWrite a helpful answer."

    response = llm.invoke([HumanMessage(content=prompt)])
    return {
        "attempts": state.get("attempts", []) + [response.content],
        "iteration": iteration + 1,
    }


def reflection_review(state: ReflectionState) -> Dict:
    attempts = state.get("attempts", [])
    latest = attempts[-1] if attempts else ""
    task = state.get("task", "")

    review = critic.invoke([HumanMessage(content=f"Task: {task}\n\nAnswer: {latest}\n\nIs this answer good? Suggest one improvement.")])
    return {"reviews": state.get("reviews", []) + [review.content]}


def reflection_revise(state: ReflectionState) -> Dict:
    attempts = state.get("attempts", [])
    reviews = state.get("reviews", [])
    latest_answer = attempts[-1] if attempts else ""
    latest_review = reviews[-1] if reviews else ""

    prompt = (
        f"Improve this answer:\n\n{latest_answer}\n\nUsing this review:\n{latest_review}\n\nWrite a better answer."
    )
    revision = llm.invoke([HumanMessage(content=prompt)])
    return {"attempts": attempts[:-1] + [revision.content]}


def reflection_continue(state: ReflectionState) -> Literal["revise", "end"]:
    iteration = state.get("iteration", 0)
    return "end" if iteration >= 3 else "revise"


reflection_graph = StateGraph(ReflectionState)
reflection_graph.add_node("act", reflection_act)
reflection_graph.add_node("review", reflection_review)
reflection_graph.add_node("revise", reflection_revise)
reflection_graph.add_edge(START, "act")
reflection_graph.add_edge("act", "review")
reflection_graph.add_edge("review", "revise")
reflection_graph.add_conditional_edges("revise", reflection_continue, {"revise": "act", "end": END})

REFLECTION_AGENT = reflection_graph.compile()

if __name__ == "__main__":
    state: ReflectionState = {
        "task": "write me a movie story grounded to india in 5 lines",
        "attempts": [],
        "reviews": [],
        "iteration": 0,
        "result": "",
    }
    print("Reflection agent example graph created. Use it in your LangGraph runtime.")
