from state import PaperState
from langgraph.graph import StateGraph, START, END
from nodes import (read_pdf_node, analyze_paper_node, explain_paper_node)

builder = StateGraph(PaperState)
builder.add_node("read_pdf", read_pdf_node)
builder.add_node("analyze_paper", analyze_paper_node)
builder.add_node("explain_paper", explain_paper_node)
builder.add_edge(START, "read_pdf")
builder.add_edge("read_pdf", "analyze_paper")
builder.add_edge("analyze_paper", "explain_paper")
builder.add_edge("explain_paper", END)

graph = builder.compile()