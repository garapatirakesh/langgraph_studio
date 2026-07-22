#!/usr/bin/env python3
from typing import Dict, List, Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

class ReactState(TypedDict):
    task: str
    thoughts: List[str]
    actions: List[str]
    observations: List[str]
    final_answer: str

llm = ChatOpenAI(model="gpt-4o", temperature=0.0)


def simple_search_tool(query: str) -> str:
    # In a real ReAct agent, this would call a tool like search, calculator, or database.
    return f"[tool result for: {query}]"


def react_think(state: ReactState) -> Dict:
    task = state.get("task", "")
    thought = f"I should use a tool to get more facts for: {task}"
    return {"thoughts": state.get("thoughts", []) + [thought]}


def react_act(state: ReactState) -> Dict:
    latest_thought = state.get("thoughts", [""])[-1]
    action = f"search: {latest_thought}"
    observation = simple_search_tool(action)
    return {
        "actions": state.get("actions", []) + [action],
        "observations": state.get("observations", []) + [observation],
    }


def react_final_answer(state: ReactState) -> Dict:
    task = state.get("task", "")
    observations = "\n".join(state.get("observations", []))
    prompt = f"Task: {task}\n\nUse these observations:\n{observations}\n\nWrite the final answer."
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"final_answer": response.content}


def react_decide(state: ReactState) -> Literal["act", "end"]:
    if len(state.get("observations", [])) >= 2:
        return "end"
    return "act"


react_graph = StateGraph(ReactState)
react_graph.add_node("think", react_think)
react_graph.add_node("act", react_act)
react_graph.add_node("decide", react_decide)
react_graph.add_node("final", react_final_answer)
react_graph.add_edge(START, "think")
react_graph.add_edge("think", "act")
react_graph.add_edge("act", "decide")
react_graph.add_conditional_edges("decide", react_decide, {"act": "act", "end": "final"})

REACT_AGENT = react_graph.compile()

if __name__ == "__main__":
    state: ReactState = {
        "task": "Find the best way to plan a weekend coding study session.",
        "thoughts": [],
        "actions": [],
        "observations": [],
        "final_answer": "",
    }
    print("ReAct agent example graph created. Use it in your LangGraph runtime.")
