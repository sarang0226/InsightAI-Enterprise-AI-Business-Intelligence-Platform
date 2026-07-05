from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    messages: List[Dict[str, Any]]
    current_dataset: Optional[str]
    tasks: List[str]
