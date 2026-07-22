from langgraph.graph import add_messages
from langchain_core.messages import BaseMessage
try:
    from typing_extensions import TypedDict
except Exception:
    from typing import TypedDict

from typing import Annotated, Sequence

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
