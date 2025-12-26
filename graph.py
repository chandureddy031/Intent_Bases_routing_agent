from langgraph.graph import StateGraph, END
from state import AgentState
from router import router_by_intent
from llm import llm



def intent_classifier(state: AgentState):
    prompt = f"""
Classify the intent into ONE word:
- explain
- summarize
- creative

Text:
{state['user_input']}

Return only the intent.
"""
    intent = llm.invoke(prompt).strip().lower()

    return {
        "intent": intent,
        "thoughts": [f"Intent classified as '{intent}'"]
    }


def explain_node(state: AgentState):
    answer = llm.invoke(f"Explain this clearly:\n{state['user_input']}")

    return {
        "response": answer,
        "thoughts": state["thoughts"] + ["Explain node used"]
    }


def summarize_node(state: AgentState):
    answer = llm.invoke(f"Summarize this briefly:\n{state['user_input']}")

    return {
        "response": answer,
        "thoughts": state["thoughts"] + ["Summarize node used"]
    }


def creative_node(state: AgentState):
    answer = llm.invoke(f"Write something creative about:\n{state['user_input']}")

    return {
        "response": answer,
        "thoughts": state["thoughts"] + ["Creative node used"]
    }



def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intent_classifier", intent_classifier)
    graph.add_node("explain", explain_node)
    graph.add_node("summarize", summarize_node)
    graph.add_node("creative", creative_node)

    graph.set_entry_point("intent_classifier")

    graph.add_conditional_edges(
        "intent_classifier",
        router_by_intent,
        {
            "explain": "explain",
            "summarize": "summarize",
            "creative": "creative",
            "end": END
        }
    )

    graph.add_edge("explain", END)
    graph.add_edge("summarize", END)
    graph.add_edge("creative", END)

    return graph.compile()
