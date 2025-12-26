def router_by_intent(state):
    intent = state.get('intent')
    
    if intent == "explain":
        return "explain"
    elif intent == "summarize":
        return "summarize"
    elif intent == "creative":
        return "creative"
    else:
        return "end"