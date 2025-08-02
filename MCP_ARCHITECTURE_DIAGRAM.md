# MCP Architecture Diagram

## System Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           AI CHAT ASSISTANT                                 │
│                         MCP Architecture Flow                               │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Browser   │    │   Mobile App    │    │   API Client    │
│   (Frontend)    │    │   (Frontend)    │    │   (Frontend)    │
└─────────┬───────┘    └─────────┬───────┘    └─────────┬───────┘
          │                      │                      │
          └──────────────────────┼──────────────────────┘
                                 │
                    ┌─────────────▼─────────────┐
                    │    Flask Chat App         │
                    │   (MCP Client)            │
                    │  ┌─────────────────────┐  │
                    │  │   ChatService       │  │
                    │  │   - process_message │  │
                    │  │   - route requests  │  │
                    │  └─────────────────────┘  │
                    │  ┌─────────────────────┐  │
                    │  │ MCPClientService    │  │
                    │  │ - get_exercises     │  │
                    │  │ - get_recipes       │  │
                    │  │ - get_workout_plan  │  │
                    │  └─────────────────────┘  │
                    └─────────────┬─────────────┘
                                  │
                    ┌─────────────▼─────────────┐
                    │      MCP Server           │
                    │   (Tool Provider)         │
                    │  ┌─────────────────────┐  │
                    │  │   Tool Registry     │  │
                    │  │ - get_exercises     │  │
                    │  │ - get_recipes       │  │
                    │  │ - get_workout_plan  │  │
                    │  └─────────────────────┘  │
                    └─────────────┬─────────────┘
                                  │
          ┌───────────────────────┼───────────────────────┐
          │                       │                       │
    ┌─────▼─────┐         ┌───────▼──────┐         ┌─────▼─────┐
    │ExerciseDB │         │Spoonacular  │         │Google     │
    │API        │         │API          │         │Gemini AI  │
    │(RapidAPI) │         │(Recipes)    │         │(LLM)      │
    └───────────┘         └─────────────┘         └───────────┘
```

## Detailed Component Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              USER INTERACTION                               │
└─────────────────────────────────────────────────────────────────────────────┘

1. User sends message: "Show me chest exercises"
   │
   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           FLASK CHAT APP (MCP CLIENT)                      │
└─────────────────────────────────────────────────────────────────────────────┘

2. ChatService.process_message()
   │
   ▼
3. TextProcessor.classify_message() → "exercise"
   │
   ▼
4. MCPClientService.get_exercises("chest")
   │
   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              MCP SERVER                                     │
└─────────────────────────────────────────────────────────────────────────────┘

5. handle_call_tool("get_exercises", {"query": "chest"})
   │
   ▼
6. ExerciseService.get_exercises("chest")
   │
   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           EXTERNAL API CALLS                               │
└─────────────────────────────────────────────────────────────────────────────┘

7. RapidAPI ExerciseDB → Returns exercise data with GIF URLs
   │
   ▼
8. Format response with exercise details and images
   │
   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              RESPONSE FLOW                                  │
└─────────────────────────────────────────────────────────────────────────────┘

9. MCP Server → MCP Client → ChatService → Web Interface
   │
   ▼
10. User sees formatted exercise list with GIF demonstrations
```

## Service Layer Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              SERVICE LAYER                                 │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  ChatService    │    │ ExerciseService │    │ RecipeService   │
│  (Orchestrator) │    │ (RapidAPI)      │    │ (Spoonacular)   │
│                 │    │                 │    │                 │
│ • process_msg   │    │ • get_exercises │    │ • get_recipes   │
│ • route_req     │    │ • filter_data   │    │ • clean_html    │
│ • build_context │    │ • format_resp   │    │ • format_resp   │
└─────────┬───────┘    └─────────┬───────┘    └─────────┬───────┘
          │                      │                      │
          └──────────────────────┼──────────────────────┘
                                 │
                    ┌─────────────▼─────────────┐
                    │    MCPClientService       │
                    │   (Bridge Layer)          │
                    │                           │
                    │ • get_exercises()         │
                    │ • get_recipes()           │
                    │ • get_workout_plan()      │
                    └───────────────────────────┘
                                 │
                    ┌─────────────▼─────────────┐
                    │      AIService            │
                    │   (Google Gemini)         │
                    │                           │
                    │ • generate_response()     │
                    │ • create_prompt()         │
                    │ • handle_conversation()   │
                    └───────────────────────────┘
```

## MCP Tool Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              MCP TOOLS                                      │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Tool: get_exercises                                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│ Input Schema:                                                               │
│ {                                                                           │
│   "type": "object",                                                        │
│   "properties": {                                                          │
│     "query": {                                                             │
│       "type": "string",                                                    │
│       "description": "Exercise query (e.g., 'chest', 'legs', 'cardio')"    │
│     }                                                                       │
│   },                                                                        │
│   "required": ["query"]                                                     │
│ }                                                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│ Output: Exercise data with name, bodyPart, target, equipment, gifUrl       │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Tool: get_recipes                                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│ Input Schema:                                                               │
│ {                                                                           │
│   "type": "object",                                                        │
│   "properties": {                                                          │
│     "query": {                                                             │
│       "type": "string",                                                    │
│       "description": "Recipe query (e.g., 'pasta', 'chicken', 'vegetarian')"│
│     }                                                                       │
│   },                                                                        │
│   "required": ["query"]                                                     │
│ }                                                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│ Output: Recipe data with title, image, readyInMinutes, servings, summary   │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Tool: get_workout_plan                                                      │
├─────────────────────────────────────────────────────────────────────────────┤
│ Input Schema:                                                               │
│ {                                                                           │
│   "type": "object",                                                        │
│   "properties": {                                                          │
│     "fitness_level": {                                                     │
│       "type": "string",                                                    │
│       "enum": ["beginner", "intermediate", "advanced"]                     │
│     },                                                                      │
│     "goals": {                                                             │
│       "type": "string",                                                    │
│       "description": "Fitness goals"                                       │
│     },                                                                      │
│     "duration": {                                                          │
│       "type": "string",                                                    │
│       "description": "Workout duration preference"                         │
│     }                                                                       │
│   },                                                                        │
│   "required": ["fitness_level", "goals"]                                   │
│ }                                                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│ Output: Personalized workout plan generated by Gemini AI                   │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Data Flow Example

```
User Input: "Show me chest exercises"
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 1. Web Interface → POST /api/chat                                           │
│    Body: {"message": "Show me chest exercises"}                            │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 2. ChatService.process_message()                                           │
│    - Classifies as "exercise" request                                      │
│    - Extracts query: "chest"                                               │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 3. MCPClientService.get_exercises("chest")                                 │
│    - Calls ExerciseService                                                 │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 4. ExerciseService.get_exercises("chest")                                  │
│    - API call to RapidAPI ExerciseDB                                       │
│    - Filters exercises containing "chest"                                  │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 5. RapidAPI ExerciseDB Response:                                           │
│    [                                                                        │
│      {                                                                      │
│        "name": "Push-ups",                                                 │
│        "bodyPart": "chest",                                                │
│        "target": "pectoralis major",                                       │
│        "equipment": "body weight",                                         │
│        "gifUrl": "https://v2.exercisedb.io/image/Q9AZhOlJ0QQgJz"          │
│      },                                                                     │
│      ...                                                                    │
│    ]                                                                        │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 6. Formatted Response:                                                      │
│    "Here are some exercises for 'chest':                                   │
│                                                                             │
│    1. **Push-ups**                                                          │
│       - Body Part: chest                                                   │
│       - Target: pectoralis major                                           │
│       - Equipment: body weight                                             │
│       - Demo GIF: [image]                                                  │
│                                                                             │
│    2. **Bench Press**                                                      │
│       ..."                                                                 │
└─────────────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 7. Web Interface displays formatted response with images                   │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Key Benefits of This Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              ARCHITECTURE BENEFITS                         │
└─────────────────────────────────────────────────────────────────────────────┘

✅ DECOUPLING: Chat app and external services are completely separated
✅ SCALABILITY: Easy to add new tools without modifying the chat app  
✅ REUSABILITY: MCP tools can be used by other applications
✅ MAINTAINABILITY: Clear separation of concerns and responsibilities
✅ EXTENSIBILITY: New tools can be added independently
✅ PROTOCOL COMPLIANCE: Follows MCP standard for tool integration
✅ CLEAN ARCHITECTURE: Well-structured, testable, and maintainable code
✅ ERROR HANDLING: Comprehensive error handling and fallback responses
✅ INPUT VALIDATION: Proper validation and sanitization of all inputs
✅ CONFIGURATION: Environment-based configuration management
``` 