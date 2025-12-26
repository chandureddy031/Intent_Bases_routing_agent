from typing import TypedDict,List,Optional

class AgentState(TypedDict) :
    user_input : str
    intent : Optional[str]
    response : Optional[str]
    thoughts : Optional[str]
    
    
    