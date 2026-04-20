import re
from models import RestaurantSearchState
from database import MOCK_RESTAURANTS


def node_input_topic(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 1: Topic Input
    # Purpose: Accept and display user's raw query
    # Input: state['topic'] = user query
    # Output: Same state (just log it)
    # Example: "grill soutn jeddah" → display it
    print(f"\n📝 NODE 1: Topic Input")
    print(f"   User Query: {state['topic']}")
    return state


def node_spell_correction(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 2: Spell Correction
    # Purpose: Fix spelling mistakes using predefined rules
    # Input: state['topic'] = raw user query
    # Output: state['corrected_topic'] = corrected query
    # Processing: Replace misspelled words (grild→grilled, soutn→South, etc.)
    # Example: "grill soutn jeddah" → "grill South Jeddah"
    print(f"\n✏️  NODE 2: Spell Correction")
    
    corrected = state['topic']
    spelling_fixes = {
        "grild": "grilled",
        "gril": "grilled",
        "south jeddah": "South Jeddah",
        "soutn": "South",
    }
    
    for mistake, correct in spelling_fixes.items():
        corrected = re.sub(mistake, correct, corrected, flags=re.IGNORECASE)
    
    print(f"   Original: {state['topic']}")
    print(f"   Corrected: {corrected}")
    
    state['corrected_topic'] = corrected
    return state


def node_normalize(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 3: Normalize Query
    # Purpose: Clean and standardize the text
    # Input: state['corrected_topic'] = corrected query
    # Output: state['normalized_query'] = cleaned query
    # Processing: Remove extra spaces, special characters (keep only letters, numbers, spaces)
    # Example: "grill South Jeddah  " → "grill South Jeddah"
    print(f"\n🔤 NODE 3: Normalize Query")
    
    normalized = state['corrected_topic']
    normalized = ' '.join(normalized.split())  # Remove extra spaces
    normalized = re.sub(r'[^a-zA-Z0-9 ]', '', normalized)  # Remove special chars
    
    print(f"   Before Normalize: {state['corrected_topic']}")
    print(f"   After Normalize: {normalized}")
    
    state['normalized_query'] = normalized
    return state


def node_ner(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 4: Named Entity Recognition (NER)
    # Purpose: Extract meaningful information from query (cuisine type, location)
    # Input: state['normalized_query'] = cleaned query
    # Output: state['extracted_entities'] = dictionary with cuisine and location
    # Processing: Search for keywords and match to cuisine types
    # Example: "grill South Jeddah" → {'cuisine': 'grilled', 'location': 'South Jeddah'}
    print(f"\n🏷️  NODE 4: Named Entity Recognition (NER)")
    
    query = state['normalized_query'].lower()
    entities = {
        'cuisine': None,
        'location': 'South Jeddah',  # Default location
        'restaurant_type': 'restaurant'
    }
    
    # Define keyword patterns for each cuisine type
    cuisine_keywords = {
        'grilled': ['grill', 'grilled', 'bbq', 'barbecue', 'charcoal', 'meat grill', 'steak'],
        'broast': ['broast', 'fried chicken', 'crispy chicken', 'fried', 'crispy'],
        'seafood': ['seafood', 'fish', 'shrimp', 'sea grill'],
        'pizza': ['pizza', 'italian', 'pizzeria'],
        'saudi': ['saudi', 'kabsa', 'rice'],
    }
    
    # Match query to cuisine type
    for cuisine, keywords in cuisine_keywords.items():
        if any(keyword in query for keyword in keywords):
            entities['cuisine'] = cuisine
            break
    
    # Extract location from query
    if 'south' in query:
        entities['location'] = 'South Jeddah'
    elif 'north' in query:
        entities['location'] = 'North Jeddah'
    elif 'center' in query or 'central' in query or 'downtown' in query:
        entities['location'] = 'Central Jeddah'
    elif 'west' in query:
        entities['location'] = 'West Jeddah'
    elif 'east' in query:
        entities['location'] = 'East Jeddah'
    
    print(f"   Extracted Entities: {entities}")
    
    state['extracted_entities'] = entities
    return state


def node_prepare_query(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 5: Prepare Query
    # Purpose: Convert extracted entities into database search filters
    # Input: state['extracted_entities'] = cuisine and location
    # Output: state['prepared_query'] = formatted search filters
    # Processing: Add additional filters (min_rating) for database search
    # Example: {'cuisine': 'grilled', 'location': 'South Jeddah', 'min_rating': 4.0}
    print(f"\n🔍 NODE 5: Prepare Query")
    
    entities = state['extracted_entities']
    
    # Create search filters
    prepared_query = {
        'cuisine': entities.get('cuisine'),
        'location': entities.get('location', 'South Jeddah'),
        'min_rating': 4.0  # Only show highly-rated restaurants
    }
    
    print(f"   Prepared Query Filters: {prepared_query}")
    
    state['prepared_query'] = str(prepared_query)
    return state


def node_search(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 6: Search in Database
    # Purpose: Query the database (MOCK_RESTAURANTS) using filters
    # Input: state['extracted_entities'] = cuisine and location filters
    # Output: state['search_results'] = list of matching restaurants
    # Processing: Loop through all restaurants, apply filters, collect matches
    # Example: filter by cuisine='grilled' and location='South Jeddah' → returns 5 restaurants
    print(f"\n🔎 NODE 6: Search in Database")
    
    entities = state['extracted_entities']
    cuisine_filter = entities.get('cuisine')
    location_filter = entities.get('location', 'South Jeddah')
    
    results = []
    for restaurant in MOCK_RESTAURANTS:
        # Filter by location (required)
        if restaurant['location'] != location_filter:
            continue
        
        # Filter by cuisine (if specified)
        if cuisine_filter and restaurant['cuisine'] != cuisine_filter:
            continue
        
        results.append(restaurant)
    
    print(f"   Found {len(results)} restaurants matching criteria")
    for res in results:
        print(f"   ✓ {res['name']} ({res['cuisine']}) - Rating: {res['rating']}")
    
    state['search_results'] = results
    return state


def node_validate(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 7: Validate Results
    # Purpose: Check if search results are valid and meet criteria
    # Input: state['search_results'] = list of restaurants from database
    # Output: state['is_valid'] = True/False, state['validation_message'] = status text
    # Processing: Check if results empty, verify all results have correct location
    # Example: 5 restaurants found and valid → is_valid=True
    print(f"\n✅ NODE 7: Validate Results")
    
    results = state['search_results']
    entities = state['extracted_entities']
    expected_location = entities.get('location', 'South Jeddah')
    
    is_valid = True
    message = ""
    
    # Validate: Results not empty
    if len(results) == 0:
        is_valid = False
        message = "No restaurants found matching your search"
    else:
        # Validate: All results from correct location
        all_correct_location = all(r['location'] == expected_location for r in results)
        if all_correct_location:
            message = f"Found {len(results)} restaurants in {expected_location}"
        else:
            is_valid = False
            message = "Some results do not match your search criteria"
    
    print(f"   Validation Status: {'✓ Valid' if is_valid else '✗ Invalid'}")
    print(f"   Message: {message}")
    
    state['is_valid'] = is_valid
    state['validation_message'] = message
    return state


def node_results(state: RestaurantSearchState) -> RestaurantSearchState:
    # NODE 8: Final Results (Last node)
    # Purpose: Finalize results based on validation status
    # Input: state['is_valid'] = validation flag, state['search_results'] = results
    # Output: state['final_results'] = results to display to user
    # Processing: Return search_results if valid, empty list if invalid
    # Example: is_valid=True → return [5 restaurants], is_valid=False → return []
    print(f"\n📊 NODE 8: Final Results")
    
    if state['is_valid']:
        # Validation passed, return all search results
        final_results = state['search_results']
        print(f"   ✓ Returning {len(final_results)} restaurants")
    else:
        # Validation failed, return empty list
        final_results = []
        print(f"   ✗ No results: {state['validation_message']}")
    
    state['final_results'] = final_results
    return state
