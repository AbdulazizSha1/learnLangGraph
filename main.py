from models import RestaurantSearchState
from graph import build_restaurant_search_graph


def run_restaurant_search(query: str):
    # FUNCTION: run_restaurant_search
    # Purpose: Execute the complete workflow for one query
    # Process:
    #   1. Build the graph (connects all 8 nodes)
    #   2. Create initial_state with empty fields (ready to fill)
    #   3. Invoke graph: passes state through all 8 nodes sequentially
    #   4. Display final results
    # Input: query = user's search text
    # Returns: final_state with all processed data
    print("\n" + "="*70)
    print("🚀 EXECUTING RESTAURANT SEARCH WORKFLOW")
    print("="*70)
    print(f"\n📌 User Query: {query}\n")
    
    # Step 1: Build the workflow graph
    graph = build_restaurant_search_graph()
    
    # Step 2: Create initial state with empty fields
    initial_state = RestaurantSearchState(
        topic=query,
        corrected_topic="",
        normalized_query="",
        extracted_entities={},
        prepared_query="",
        search_results=[],
        is_valid=False,
        validation_message="",
        final_results=[]
    )
    
    print("\n" + "-"*70)
    print("WORKFLOW EXECUTION:")
    print("-"*70)
    
    # Step 3: Run the graph - passes state through all 8 nodes
    final_state = graph.invoke(initial_state)
    
    # Step 4: Display results
    print("\n" + "="*70)
    print("📈 FINAL RESULTS")
    print("="*70)
    
    if final_state['final_results']:
        print(f"\n✓ Found {len(final_state['final_results'])} restaurants:\n")
        for i, restaurant in enumerate(final_state['final_results'], 1):
            print(f"{i}. {restaurant['name']}")
            print(f"   Type: {restaurant['cuisine']}")
            print(f"   Location: {restaurant['location']}")
            print(f"   Rating: {'⭐' * int(restaurant['rating'])} ({restaurant['rating']})")
            print(f"   Phone: {restaurant['phone']}\n")
    else:
        print(f"\n✗ {final_state['validation_message']}\n")
    
    return final_state


if __name__ == "__main__":
    # MAIN ENTRY POINT: Runs when you execute: python main.py
    # Process:
    #   1. Print welcome message
    #   2. Get user input for search query
    #   3. Call run_restaurant_search(query)
    #   4. The query executes the full 8-node workflow
    print("\n" + "="*70)
    print("🎯 LANGGRAPH RESTAURANT SEARCH WORKFLOW - INTERACTIVE MODE")
    print("="*70)
    print("\nAvailable cuisines: grilled, broast, seafood, pizza, saudi")
    print("Available locations: South, North, Central, West, East (Jeddah)")
    print("\nExamples:")
    print("  'broast in north jeddah'")
    print("  'pizza south'")
    print("  'seafood central'")
    
    while True:
        print("\n" + "-"*70)
        user_query = input("\n🔍 Enter your search query (or 'quit' to exit): ").strip()
        
        if user_query.lower() == 'quit':
            print("\n👋 Thank you for using the Restaurant Search System!")
            break
        
        if not user_query:
            print("❌ Please enter a valid query")
            continue
        
        result = run_restaurant_search(user_query)
