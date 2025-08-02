# AI Chat Assistant - MCP Integration

A modern, well-architected chat application that acts as an MCP (Model Context Protocol) client, providing exercise recommendations and delicious recipes through an MCP server. Built with Flask, Gemini LLM, and integrated with RapidAPI ExerciseDB and Spoonacular APIs.

## 🏗️ Architecture Overview

This application follows a **Clean Architecture** pattern with proper separation of concerns and implements a **client-server MCP architecture**:

```
chat-app/
├── app/                          # Main application package
│   ├── __init__.py              # Application factory
│   ├── config.py                # Configuration management
│   ├── api/                     # API layer (REST endpoints)
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── main/                    # Web interface layer
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── services/                # Business logic layer
│   │   ├── __init__.py
│   │   ├── chat_service.py      # Main orchestration service
│   │   ├── exercise_service.py  # Exercise API integration
│   │   ├── recipe_service.py    # Recipe API integration
│   │   └── ai_service.py        # AI/LLM integration
│   ├── utils/                   # Utility functions
│   │   ├── __init__.py
│   │   ├── text_processor.py    # Text processing utilities
│   │   └── validators.py        # Input validation
│   └── templates/               # Frontend templates
│       └── index.html
├── mcp_server.py                # MCP server implementation
├── run_mcp_server.py            # MCP server runner
├── run.py                       # Application entry point
├── pyproject.toml              # Poetry dependencies
├── requirements.txt            # Pip dependencies
└── README.md                   # This file
```

## 🎯 Features

- 🤖 **AI-Powered Chat**: Powered by Google's Gemini LLM for natural conversations
- 💪 **Exercise Recommendations**: Get personalized workout suggestions from RapidAPI ExerciseDB
- 🍳 **Recipe Discovery**: Find delicious recipes from Spoonacular API
- 🎨 **Modern UI**: Beautiful, responsive chat interface
- ⚡ **Real-time Responses**: Instant AI responses with loading indicators
- 📱 **Mobile Friendly**: Responsive design that works on all devices
- 🏗️ **Clean Architecture**: Well-structured, maintainable codebase
- 🔒 **Input Validation**: Comprehensive validation and sanitization
- 🚀 **Scalable Design**: Easy to extend and modify
- 🔌 **MCP Integration**: Client-server architecture with MCP protocol

## 🏛️ Architecture Principles

### 1. **Separation of Concerns**
- **API Layer**: Handles HTTP requests/responses
- **Service Layer**: Contains business logic
- **Utility Layer**: Provides helper functions
- **Configuration Layer**: Manages app settings

### 2. **Dependency Injection**
- Services are injected into the main chat service
- Easy to test and mock dependencies
- Loose coupling between components

### 3. **Single Responsibility**
- Each service has a specific purpose
- Clear boundaries between different functionalities
- Easy to maintain and extend

### 4. **Configuration Management**
- Environment-based configuration
- Support for development, production, and testing
- Secure API key management

## 🛠️ Tech Stack

- **Backend**: Flask (Python) with Blueprint architecture
- **AI**: Google Gemini LLM
- **APIs**: 
  - RapidAPI ExerciseDB (exercises)
  - Spoonacular (recipes)
- **Frontend**: HTML5, CSS3, JavaScript
- **Package Manager**: Poetry
- **MCP Server**: Model Context Protocol integration
- **Architecture**: Clean Architecture with Service Layer pattern

## 🔌 MCP Architecture

The application implements a **client-server MCP architecture**:

### MCP Server (`mcp_server.py`)
- **Purpose**: Exposes tools for external API access
- **Tools Available**:
  - `get_exercises`: Fetches exercise data from RapidAPI ExerciseDB
  - `get_recipes`: Fetches recipe data from Spoonacular API
  - `get_workout_plan`: Generates personalized workout plans using Gemini AI
- **Communication**: Uses WebSocket protocol for real-time communication

### Flask Chat App (MCP Client)
- **Purpose**: Provides web interface and chat functionality
- **MCP Client Service**: Handles communication with MCP server
- **Integration**: Routes exercise and recipe requests through MCP tools
- **Benefits**: Decoupled architecture, scalable tool integration

## 📋 Prerequisites

- Python 3.9 or higher
- Poetry (for dependency management)
- API Keys:
  - Google Gemini API Key
  - RapidAPI Key (for ExerciseDB)
  - Spoonacular API Key

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd chat-app
   ```

2. **Install dependencies using Poetry**
   ```bash
   poetry install
   ```

3. **Activate the virtual environment**
   ```bash
   poetry shell
   ```

4. **Start the MCP Server** (in a separate terminal)
   ```bash
   python run_mcp_server.py
   ```

5. **Start the Flask Chat App** (in another terminal)
   ```bash
   python run.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

### Architecture Flow
1. **MCP Server** runs independently and exposes tools
2. **Flask Chat App** connects to MCP server as a client
3. **User requests** are routed through MCP tools to external APIs
4. **Responses** are returned through the MCP protocol back to the chat interface

## ⚙️ Configuration

The application uses environment-based configuration:

```bash
# Set environment variables
export FLASK_CONFIG=development
export RAPIDAPI_KEY=your_rapidapi_key
export SPOONACULAR_API_KEY=your_spoonacular_key
export GOOGLE_API_KEY=your_gemini_key
```

### Configuration Classes

- **DevelopmentConfig**: Debug mode, detailed logging
- **ProductionConfig**: Optimized for production
- **TestingConfig**: For unit testing

## 🏗️ Architecture Details

### Service Layer

#### ChatService
- **Purpose**: Main orchestration service
- **Responsibilities**: 
  - Message processing and routing
  - Conversation history management
  - Response generation coordination

#### ExerciseService
- **Purpose**: Exercise-related operations
- **Responsibilities**:
  - RapidAPI ExerciseDB integration
  - Exercise filtering and processing
  - Error handling for exercise API calls

#### RecipeService
- **Purpose**: Recipe-related operations
- **Responsibilities**:
  - Spoonacular API integration
  - Recipe data processing
  - HTML cleaning and formatting

#### AIService
- **Purpose**: AI/LLM operations
- **Responsibilities**:
  - Gemini LLM integration
  - Prompt engineering
  - Response generation

### Utility Layer

#### TextProcessor
- **Purpose**: Text processing utilities
- **Responsibilities**:
  - Message classification
  - Query extraction
  - Response formatting

#### Validators
- **Purpose**: Input validation
- **Responsibilities**:
  - Request validation
  - Input sanitization
  - API key validation

## 📡 API Endpoints

### REST API

- `GET /` - Main chat interface
- `POST /api/chat` - Send chat messages
- `GET /api/exercises?query=<search>` - Get exercise recommendations
- `GET /api/recipes?query=<search>` - Get recipe recommendations

### Request/Response Examples

#### Chat Request
```json
{
  "message": "Show me chest exercises"
}
```

#### Chat Response
```json
{
  "response": "Here are some exercises that might help:\n\n1. **Push-ups**\n   - Body Part: chest\n   - Target: pectoralis major\n   - Equipment: body weight\n\n2. **Bench Press**\n   - Body Part: chest\n   - Target: pectoralis major\n   - Equipment: barbell",
  "timestamp": "2025-08-02T18:30:00"
}
```

## 🔧 Development

### Running in Development Mode

```bash
# Set development configuration
export FLASK_CONFIG=development

# Run with debug mode
python run.py
```

### Code Structure

```
app/
├── api/                 # API endpoints
├── main/               # Web interface
├── services/           # Business logic
├── utils/              # Utilities
└── templates/          # Frontend
```

### Adding New Features

1. **New Service**: Create in `app/services/`
2. **New API Endpoint**: Add to `app/api/routes.py`
3. **New Utility**: Add to `app/utils/`
4. **New Template**: Add to `app/templates/`

### Testing

```bash
# Run tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=app tests/
```

## 🚀 Deployment

### Production Deployment

1. **Set production configuration**
   ```bash
   export FLASK_CONFIG=production
   ```

2. **Use production WSGI server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app('production')"
   ```

3. **Environment variables**
   ```bash
   export SECRET_KEY=your-secure-secret-key
   export RAPIDAPI_KEY=your-key
   export SPOONACULAR_API_KEY=your-key
   export GOOGLE_API_KEY=your-key
   ```

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:create_app('production')"]
```

## 🔒 Security

- **Input Validation**: All user inputs are validated and sanitized
- **API Key Management**: Secure environment variable handling
- **CORS Configuration**: Proper cross-origin resource sharing
- **Error Handling**: Comprehensive error handling without exposing internals

## 📊 Monitoring & Logging

- **Application Logs**: Structured logging for debugging
- **API Monitoring**: Request/response logging
- **Error Tracking**: Comprehensive error handling and reporting

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Follow the architecture patterns
4. Add tests for new functionality
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Development Guidelines

- Follow the existing architecture patterns
- Add proper error handling
- Include input validation
- Write comprehensive tests
- Update documentation

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the troubleshooting section above
- Review the API documentation for RapidAPI and Spoonacular
- Open an issue on the repository

## 🔮 Future Enhancements

- [ ] User authentication and profiles
- [ ] Save favorite exercises and recipes
- [ ] Workout tracking and progress monitoring
- [ ] Recipe scaling and meal planning
- [ ] Voice input/output capabilities
- [ ] Mobile app version
- [ ] Social features and sharing
- [ ] Advanced AI features (conversation memory, personalization)
- [ ] Database integration for persistent storage
- [ ] Real-time notifications
- [ ] Multi-language support 