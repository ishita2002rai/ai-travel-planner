from __future__ import annotations

from typing import TypedDict, Annotated, List, Union
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage

from src.llm import llm, itinerary_prompt


# ---------------------------
# 1) Define State
# ---------------------------
class PlannerState(TypedDict):
    messages: Annotated[List[Union[HumanMessage, AIMessage]], "Messages in conversation"]
    city: str
    interests: List[str]
    itinerary: str


# ---------------------------
# 2) Node Functions
# ---------------------------
def set_city(state: PlannerState) -> PlannerState:
    """
    City should already be placed into the state by UI before graph runs.
    This node exists to keep flow explicit and resume-worthy.
    """
    if not state["city"].strip():
        raise ValueError("City cannot be empty.")
    state["messages"].append(HumanMessage(content=f"City: {state['city']}"))
    return state


def set_interests(state: PlannerState) -> PlannerState:
    """
    Interests should already be placed into the state by UI before graph runs.
    """
    if not state["interests"]:
        raise ValueError("Interests cannot be empty.")
    state["messages"].append(HumanMessage(content=f"Interests: {', '.join(state['interests'])}"))
    return state


def generate_itinerary(state: PlannerState) -> PlannerState:
    response = llm.invoke(
        itinerary_prompt.format_messages(
            city=state["city"],
            interests=", ".join(state["interests"]),
        )
    )

    state["itinerary"] = response.content
    state["messages"].append(AIMessage(content=response.content))
    return state


# ---------------------------
# 3) Build the Graph
# ---------------------------
def build_graph():
    workflow = StateGraph(PlannerState)

    workflow.add_node("set_city", set_city)
    workflow.add_node("set_interests", set_interests)
    workflow.add_node("generate_itinerary", generate_itinerary)

    workflow.set_entry_point("set_city")
    workflow.add_edge("set_city", "set_interests")
    workflow.add_edge("set_interests", "generate_itinerary")
    workflow.add_edge("generate_itinerary", END)

    return workflow.compile()


# graph instance
app_graph = build_graph()


# ---------------------------
# 4) Function to run graph
# ---------------------------
def run_travel_planner(city: str, interests: str) -> str:
    # Initialize state
    state: PlannerState = {
        "messages": [],
        "city": city.strip(),
        "interests": [x.strip() for x in interests.split(",") if x.strip()],
        "itinerary": "",
    }

    final_state = None
    for output in app_graph.stream(state):
        final_state = output

    # final_state is like {"generate_itinerary": {...}}
    if not final_state:
        return "❌ Something went wrong."

    # extract itinerary from last node output
    last_node_key = list(final_state.keys())[-1]
    return final_state[last_node_key]["itinerary"]
