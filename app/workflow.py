from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.triage_agent import classify_incident
from agents.investigation_agent import investigate_incident
from agents.root_cause_agent import identify_root_cause
from agents.resolution_agent import suggest_resolution


class TraceOpsState(TypedDict):
    incident: dict
    service_status: str
    priority: str
    investigation: dict
    root_cause: dict
    resolution: dict
    verification: dict


def triage_node(state):
    return {
        "priority": classify_incident(state["incident"])
    }


def investigation_node(state):
    return {
        "investigation": investigate_incident(state["incident"])
    }


def root_cause_node(state):
    return {
        "root_cause": identify_root_cause(state["investigation"])
    }


def resolution_node(state):
    return {
        "resolution": suggest_resolution(state["root_cause"])
    }


graph = StateGraph(TraceOpsState)

graph.add_node("triage", triage_node)
graph.add_node("investigation", investigation_node)
graph.add_node("root_cause", root_cause_node)
graph.add_node("resolution", resolution_node)

graph.add_edge(START, "triage")
graph.add_edge("triage", "investigation")
graph.add_edge("investigation", "root_cause")
graph.add_edge("root_cause", "resolution")
graph.add_edge("resolution", END)

traceops_workflow = graph.compile()