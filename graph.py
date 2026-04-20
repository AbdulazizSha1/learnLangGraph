# GRAPH.PY - Connects all nodes in order
# Purpose: Define workflow sequence
# What it does: 
#   - Add each node (1-8) to the graph
#   - Connect them in sequence: topic -> spell_correction -> normalize -> ... -> results
#   - Compile everything into a runnable workflow
# Result: A graph that processes state through all 8 nodes in order

from langgraph.graph import StateGraph
from models import RestaurantSearchState
from nodes import (
    node_input_topic,
    node_spell_correction,
    node_normalize,
    node_ner,
    node_prepare_query,
    node_search,
    node_validate,
    node_results
)


def build_restaurant_search_graph():
    print("\n" + "="*70)
    print("🏗️  BUILDING RESTAURANT SEARCH GRAPH")
    print("="*70)
    
    workflow = StateGraph(RestaurantSearchState)
    
    workflow.add_node("topic", node_input_topic)
    workflow.add_node("spell_correction", node_spell_correction)
    workflow.add_node("normalize", node_normalize)
    workflow.add_node("ner", node_ner)
    workflow.add_node("prepare_query", node_prepare_query)
    workflow.add_node("search", node_search)
    workflow.add_node("validate", node_validate)
    workflow.add_node("results", node_results)
    
    workflow.set_entry_point("topic")
    workflow.add_edge("topic", "spell_correction")
    workflow.add_edge("spell_correction", "normalize")
    workflow.add_edge("normalize", "ner")
    workflow.add_edge("ner", "prepare_query")
    workflow.add_edge("prepare_query", "search")
    workflow.add_edge("search", "validate")
    workflow.add_edge("validate", "results")
    workflow.set_finish_point("results")
    
    graph = workflow.compile()
    
    print("✓ Graph built successfully!")
    print("\nGraph Structure:")
    print("  START")
    print("    ↓")
    print("  1  Topic Input")
    print("    ↓")
    print("  2  Spell Correction")
    print("    ↓")
    print("  3  Normalize")
    print("    ↓")
    print("  4  NER - Extract Entities")
    print("    ↓")
    print("  5  Prepare Query")
    print("    ↓")
    print("  6  Search")
    print("    ↓")
    print("  7  Validate")
    print("    ↓")
    print("  8  Results")
    print("    ↓")
    print("  END")
    
    return graph
