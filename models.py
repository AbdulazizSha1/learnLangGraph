from typing import TypedDict, List


class RestaurantSearchState(TypedDict):
    # Example flow: "grill soutn jeddah" → processed → final results
    
    topic: str
    # Initial input from user
    # Example: "grill soutn jeddah"
    
    corrected_topic: str
    # After spelling correction
    # Example: "grill South Jeddah"
    
    normalized_query: str
    # After cleaning and standardizing
    # Example: "grill South Jeddah"
    
    extracted_entities: dict
    # Extracted meanings: cuisine type and location
    # Example: {'cuisine': 'grilled', 'location': 'South Jeddah'}
    # Note: Very similar to prepared_query, but raw extraction from text
    
    prepared_query: str
    # Search filters ready for database
    # Example: "{'cuisine': 'grilled', 'location': 'South Jeddah', 'min_rating': 4.0}"
    # Note: Almost identical to extracted_entities, only adds min_rating filter
    
    search_results: List[dict]
    # Results from database
    # Example: [restaurant1, restaurant2, restaurant3, ...]
    
    is_valid: bool
    # Validation status: True if results found, False if empty
    
    validation_message: str
    # Status message
    # Example: "Found 5 restaurants in South Jeddah"
    
    final_results: List[dict]
    # Final results to display to user
