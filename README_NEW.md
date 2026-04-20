# Restaurant Search Workflow

LangGraph workflow for searching grilled restaurants in South Jeddah.

## Project Structure

The project is organized into separate modules for better maintainability:

```
models.py          - State definitions and data models
database.py        - Mock restaurant database
nodes.py           - Individual node functions (8 processing steps)
graph.py           - Graph construction and compilation
main.py            - Main entry point and workflow execution
```

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Running the Workflow

```bash
python main.py
```

### Example Queries

- "I want a grilled restaurant in South Jeddah"
- "BBQ grill South Jeddah"
- "Charcoal grilled meat South"

## Workflow Steps

1. **Topic Input** - Accept user query
2. **Spell Correction** - Fix spelling errors
3. **Normalize** - Clean and standardize text
4. **NER** - Extract entities (cuisine, location)
5. **Prepare Query** - Build search filters
6. **Search** - Query database
7. **Validate** - Validate results
8. **Results** - Format and return final results

## File Descriptions

### models.py
Defines `RestaurantSearchState` TypedDict that holds all data flowing through the workflow.

### database.py
Contains `MOCK_RESTAURANTS` with 5 grilled restaurants in South Jeddah and 1 seafood in North Jeddah.

### nodes.py
Contains all 8 node functions:
- `node_input_topic`
- `node_spell_correction`
- `node_normalize`
- `node_ner`
- `node_prepare_query`
- `node_search`
- `node_validate`
- `node_results`

### graph.py
`build_restaurant_search_graph()` - Constructs and compiles the LangGraph workflow.

### main.py
`run_restaurant_search(query)` - Executes the workflow with a given query.
Entry point with test queries.

## Features

- Full English implementation
- Modular file structure
- Searches for grilled restaurants in South Jeddah
- 8-step processing pipeline
- Entity extraction (NER)
- Result validation
- Phone numbers and ratings included

## Example Output

```
✓ Found 5 restaurants:

1. Eastern Grill Palace
   Type: grilled
   Location: South Jeddah
   Rating: ⭐⭐⭐⭐ (4.7)
   Phone: +966-12-234-5678
```
