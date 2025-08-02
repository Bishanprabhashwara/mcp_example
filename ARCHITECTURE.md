# Architecture Documentation

## Overview

The AI Chat Assistant has been restructured following **Clean Architecture** principles with proper separation of concerns, making it scalable, maintainable, and testable.

## 🏗️ Architecture Layers

### 1. **Presentation Layer** (`app/api/`, `app/main/`)
- **Purpose**: Handle HTTP requests and responses
- **Components**:
  - `app/api/routes.py` - REST API endpoints
  - `app/main/routes.py` - Web interface routes
  - `app/templates/index.html` - Frontend template

### 2. **Business Logic Layer** (`app/services/`)
- **Purpose**: Contains all business logic and external integrations
- **Components**:
  - `ChatService` - Main orchestration service
  - `ExerciseService` - Exercise API integration
  - `RecipeService` - Recipe API integration
  - `AIService` - AI/LLM integration

### 3. **Utility Layer** (`app/utils/`)
- **Purpose**: Helper functions and utilities
- **Components**:
  - `TextProcessor` - Text processing and formatting
  - `Validators` - Input validation and sanitization

### 4. **Configuration Layer** (`app/config.py`)
- **Purpose**: Application configuration management
- **Features**:
  - Environment-based configuration
  - Multiple config classes (Development, Production, Testing)
  - Secure API key management

## 🔄 Data Flow

```
User Request → API Layer → Service Layer → External APIs → Response
     ↓              ↓           ↓              ↓           ↓
  Frontend    →  Routes   →  Services   →  APIs      →  JSON Response
```

## 🏛️ Design Patterns Used

### 1. **Factory Pattern**
- **Application Factory**: `create_app()` function creates Flask app instances
- **Configuration Factory**: Different config classes for different environments

### 2. **Dependency Injection**
- Services are injected into the main `ChatService`
- Loose coupling between components
- Easy to test and mock

### 3. **Service Layer Pattern**
- Business logic separated from presentation layer
- Each service has a single responsibility
- Clear interfaces between services

### 4. **Blueprint Pattern**
- Flask blueprints for modular routing
- Separate API and main application routes
- Easy to extend and maintain

## 📁 File Structure

```
app/
├── __init__.py              # Application factory
├── config.py                # Configuration management
├── api/                     # API layer
│   ├── __init__.py
│   └── routes.py           # REST API endpoints
├── main/                    # Web interface layer
│   ├── __init__.py
│   └── routes.py           # Web routes
├── services/                # Business logic layer
│   ├── __init__.py
│   ├── chat_service.py     # Main orchestration
│   ├── exercise_service.py # Exercise API integration
│   ├── recipe_service.py   # Recipe API integration
│   └── ai_service.py       # AI/LLM integration
├── utils/                   # Utility layer
│   ├── __init__.py
│   ├── text_processor.py   # Text processing
│   └── validators.py       # Input validation
└── templates/               # Frontend templates
    └── index.html          # Chat interface
```

## 🔧 Service Architecture

### ChatService (Orchestrator)
```python
class ChatService:
    def __init__(self):
        self.exercise_service = ExerciseService()
        self.recipe_service = RecipeService()
        self.ai_service = AIService()
        self.text_processor = TextProcessor()
```

**Responsibilities**:
- Message processing and routing
- Conversation history management
- Response generation coordination
- Service orchestration

### ExerciseService
```python
class ExerciseService:
    def get_exercises(self, query: str) -> List[Dict[str, Any]]
    def get_exercise_by_id(self, exercise_id: str) -> Dict[str, Any]
    def get_exercises_by_body_part(self, body_part: str) -> List[Dict[str, Any]]
```

**Responsibilities**:
- RapidAPI ExerciseDB integration
- Exercise filtering and processing
- Error handling for exercise API calls

### RecipeService
```python
class RecipeService:
    def get_recipes(self, query: str) -> List[Dict[str, Any]]
    def get_recipe_by_id(self, recipe_id: int) -> Dict[str, Any]
    def search_recipes_by_ingredients(self, ingredients: List[str]) -> List[Dict[str, Any]]
```

**Responsibilities**:
- Spoonacular API integration
- Recipe data processing
- HTML cleaning and formatting

### AIService
```python
class AIService:
    def generate_response(self, user_message: str, context: str = "") -> str
    def generate_workout_plan(self, fitness_level: str, goals: str, duration: str) -> str
    def generate_nutrition_advice(self, query: str) -> str
```

**Responsibilities**:
- Gemini LLM integration
- Prompt engineering
- Response generation

## 🔒 Security Features

### Input Validation
- All user inputs are validated using `validators.py`
- Request sanitization to prevent injection attacks
- Length limits and format validation

### API Key Management
- Environment variable-based configuration
- Secure handling of sensitive keys
- Validation of API key formats

### Error Handling
- Comprehensive error handling without exposing internals
- Graceful degradation when external APIs fail
- User-friendly error messages

## 🧪 Testing Strategy

### Unit Testing
- Each service can be tested independently
- Mock external dependencies
- Test business logic in isolation

### Integration Testing
- Test API endpoints
- Test service interactions
- Test external API integrations

### Example Test Structure
```python
def test_chat_service_exercise_request():
    # Arrange
    chat_service = ChatService()
    mock_exercise_service = Mock()
    chat_service.exercise_service = mock_exercise_service
    
    # Act
    response = chat_service.process_message("Show me chest exercises")
    
    # Assert
    assert "exercises" in response.lower()
    mock_exercise_service.get_exercises.assert_called_once()
```

## 🚀 Deployment Architecture

### Development
```bash
export FLASK_CONFIG=development
python run.py
```

### Production
```bash
export FLASK_CONFIG=production
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app('production')"
```

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:create_app('production')"]
```

## 📊 Monitoring & Logging

### Application Logs
- Structured logging for debugging
- Different log levels for different environments
- Request/response logging

### Error Tracking
- Comprehensive error handling
- Error categorization and reporting
- Performance monitoring

## 🔮 Scalability Considerations

### Horizontal Scaling
- Stateless services allow easy scaling
- Load balancer can distribute requests
- Database can be separated if needed

### Performance Optimization
- Caching layer can be added
- Database connection pooling
- Async processing for heavy operations

### Microservices Migration
- Services are already separated
- Easy to extract into microservices
- Clear service boundaries

## 🛠️ Development Guidelines

### Adding New Features
1. **New Service**: Create in `app/services/`
2. **New API Endpoint**: Add to `app/api/routes.py`
3. **New Utility**: Add to `app/utils/`
4. **New Template**: Add to `app/templates/`

### Code Standards
- Follow PEP 8 style guide
- Add type hints for all functions
- Write comprehensive docstrings
- Include error handling

### Testing Requirements
- Unit tests for all services
- Integration tests for API endpoints
- Mock external dependencies
- Maintain high test coverage

## 📈 Benefits of This Architecture

### 1. **Maintainability**
- Clear separation of concerns
- Easy to locate and fix issues
- Modular code structure

### 2. **Testability**
- Services can be tested independently
- Easy to mock dependencies
- Clear interfaces for testing

### 3. **Scalability**
- Services can be scaled independently
- Easy to add new features
- Clear service boundaries

### 4. **Security**
- Input validation at multiple layers
- Secure configuration management
- Comprehensive error handling

### 5. **Flexibility**
- Easy to swap implementations
- Support for multiple configurations
- Extensible architecture

This architecture provides a solid foundation for a production-ready application that can scale and evolve over time. 