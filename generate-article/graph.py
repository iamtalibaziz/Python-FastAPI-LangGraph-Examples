from langgraph.graph import StateGraph, END
from models import ArticleState
from agents import planner_node, researcher_node, create_outline_node, writer_node

def build_graph():
    builder = StateGraph(ArticleState)

    builder.add_node("planner", planner_node)
    builder.add_node("researcher", researcher_node)
    builder.add_node("create_outline", create_outline_node)
    builder.add_node("writer", writer_node)

    builder.set_entry_point("planner")
    builder.add_edge("planner", "researcher")
    builder.add_edge("researcher", "create_outline")
    builder.add_edge("create_outline", "writer")
    builder.add_edge("writer", END)

    return builder.compile()
