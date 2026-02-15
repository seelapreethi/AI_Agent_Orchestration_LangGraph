from typing import TypedDict, Optional

class AgentState(TypedDict):
    input: str
    research: Optional[str]
    draft: Optional[str]
    review: Optional[str]
    final_output: Optional[str]
