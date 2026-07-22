
#!/usr/bin/env python3
"""
LangGraph: COMPLEX RIVER CROSSING PUZZLE
SAME HARD TASK → 4 AGENTS FAIL/SUCCEED DIFFERENTLY
Task: Cabbage/Goat/Lion puzzle (ReAct+Reflection FAIL, Reflexion+Tree SUCCEED)
"""

import os
from typing import Annotated, Dict, List, Literal
from langgraph.graph import END, StateGraph, START
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI



# # COMPLEX PUZZLE (Designed to TRICK simple agents)
# PUZZLE = """Suppose I have a grass, a goat and a lion, and I need to get them across a river. 
# I have a boat that can only carry myself and a single other item. 
# I am not allowed to leave the grass and lion alone together, 
# and I am not allowed to leave the lion and goat alone together. 
# How can I safely get all three across? also tell me trains between hyderabad and bangalore"""

PUZZLE = """if evelen has 5 E's in it how many e's are there in thirteen?"""

# CORRECT_SOLUTION = """
# 1. Take lion across (leave goat+cabbage)
# 2. Return alone  
# 3. Take cabbage across (leave goat alone)  
# 4. Bring lion back (leave cabbage alone)
# 5. Take goat across (leave lion alone)
# 6. Return alone
# 7. Take lion across ✓
#"""

#PUZZLE = """pick two random 6 digit numbers and multiply them together"""


import getpass
import os

if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter your OpenAI API key: ")
 #from langchain.chat_models import ChatOpenAI
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # e.g., "gpt-4o", "gpt-4o-mini", "omni-gpt-4", "omni-gpt-4-mini"
    # stream_usage=True,
    temperature=0.0,
    max_tokens=2000,
    # timeout=None,
    #reasoning_effort="low",
    # max_retries=2,
    # api_key="...",  # if you prefer to pass api key in directly instead of using env vars
    # base_url="...",
    # organization="...",
    # other params...
)  

criticllm = ChatOpenAI(
    model="gpt-5.1"
) 


class ReflexionState(TypedDict):
    task: str
    attempts: List[str]
    reflections: List[str]
    iteration: int
    result: str

def reflexion_act(state: ReflexionState) -> Dict:
    iteration = state.get("iteration", 0)
    reflections = state.get("reflections", [])
    attempts = state.get("attempts", [])
    task = state.get("task", "")
    #context = "\n".join(reflections[-1:]) if reflections else ""
    prompt = f"Reflexion to act upon #{reflections[-1:]} : plesae follow the instruction {task}\n you are task is to solve this: {PUZZLE}\nNEW ATTEMPT:"
    msg = llm.invoke([HumanMessage(content=prompt)])
    print(msg.content)
    return {"attempts": attempts + [msg.content], "iteration": iteration + 1}

def reflexion_reflect(state: ReflexionState) -> Dict:
    attempts = state.get("attempts", [])
    latest = attempts[-1] if attempts else ""
    task = state.get("task", "")
    reflection = criticllm.invoke([HumanMessage(f"{task}\nAttempt: {latest}\nREFLECT: please understand the pattern of the question , don't try to correct the user by counting the letetrs, observe the patterns in it and reflect on it?")])
    return {"reflections": state.get("reflections", []) + [reflection.content]}

def reflexion_continue(state: ReflexionState) -> Literal["reflect", "end"]:
    iteration = state.get("iteration", 0)
    return "end" if iteration >= 4 else "reflect"  # More iterations needed

reflexion_graph = StateGraph(ReflexionState)
reflexion_graph.add_node("act", reflexion_act)
reflexion_graph.add_node("reflect", reflexion_reflect)
reflexion_graph.add_edge(START, "act")
reflexion_graph.add_conditional_edges("act", reflexion_continue, {"reflect": "reflect", "end": END})
reflexion_graph.add_edge("reflect", "act")
REFLEXION_AGENT = reflexion_graph.compile()