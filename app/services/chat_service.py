"""
Chat Service - Main Orchestration Layer
======================================

This module contains the ChatService class, which serves as the main orchestration
layer for all chat-related operations in the AI Chat Assistant application.

The ChatService acts as a coordinator between:
- User input processing and classification
- Exercise recommendations (via MCP Client)
- Recipe suggestions (via MCP Client)
- General AI conversation (via AI Service)
- Conversation history management

Architecture:
- Service Layer Pattern
- Dependency Injection
- Message Classification and Routing
- Conversation Context Management

Responsibilities:
- Process user messages and determine intent
- Route requests to appropriate services
- Maintain conversation history
- Generate contextual responses
- Handle errors gracefully

Dependencies:
- MCPClientService: For exercise and recipe data
- AIService: For general conversation
- TextProcessor: For message classification and query extraction

Author: AI Assistant
Date: 2025
"""

from datetime import datetime
from app.services.mcp_client_service import MCPClientService
from app.services.ai_service import AIService
from app.utils.text_processor import TextProcessor

class ChatService:
    """
    Main chat service that orchestrates all chat-related operations.
    
    This class serves as the central coordinator for the chat application,
    managing message processing, service routing, and conversation history.
    It implements the Service Layer pattern to separate business logic
    from the web layer.
    
    The service handles three types of requests:
    1. Exercise requests - routed to MCP Client for exercise data
    2. Recipe requests - routed to MCP Client for recipe data
    3. General conversation - routed to AI Service for natural language responses
    
    Attributes:
        conversation_history (list): List of message dictionaries with role, content, and timestamp
        mcp_client (MCPClientService): Service for exercise and recipe data
        ai_service (AIService): Service for general AI conversation
        text_processor (TextProcessor): Utility for message classification and query extraction
    """
    
    def __init__(self):
        """
        Initialize the ChatService with required dependencies.
        
        Creates instances of all required services and initializes
        the conversation history for context management.
        """
        # Initialize conversation history for context management
        self.conversation_history = []
        
        # Initialize service dependencies using dependency injection
        self.mcp_client = MCPClientService()  # For exercise and recipe data
        self.ai_service = AIService()         # For general AI conversation
        self.text_processor = TextProcessor() # For message processing
    
    def add_message(self, role: str, content: str) -> None:
        """
        Add a message to the conversation history.
        
        Stores messages with metadata for context building and conversation
        tracking. This enables the AI to maintain context across multiple
        exchanges.
        
        Args:
            role (str): Message sender role ('user' or 'assistant')
            content (str): The message content
        """
        self.conversation_history.append({
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_exercises(self, query: str) -> str:
        """
        Get exercise recommendations from the MCP client.
        
        Delegates exercise requests to the MCP client service,
        which handles communication with the exercise database.
        
        Args:
            query (str): Exercise search query (e.g., 'chest', 'legs')
        
        Returns:
            str: Formatted exercise recommendations with GIF URLs
        """
        return self.mcp_client.get_exercises(query)
    
    def get_recipes(self, query: str) -> str:
        """
        Get recipe recommendations from the MCP client.
        
        Delegates recipe requests to the MCP client service,
        which handles communication with the recipe database.
        
        Args:
            query (str): Recipe search query (e.g., 'pasta', 'chicken')
        
        Returns:
            str: Formatted recipe recommendations with image URLs
        """
        return self.mcp_client.get_recipes(query)
    
    def get_weather(self, city: str, country_code: str = None) -> str:
        """
        Get weather information from the MCP client.
        
        Delegates weather requests to the MCP client service,
        which handles communication with the weather API.
        
        Args:
            city (str): City name (e.g., 'London', 'New York')
            country_code (str): Optional country code (e.g., 'US', 'GB')
        
        Returns:
            str: Formatted weather information with emojis and details
        """
        return self.mcp_client.get_weather(city, country_code)
    
    def get_weather_forecast(self, city: str, days: int = 5, country_code: str = None) -> str:
        """
        Get weather forecast from the MCP client.
        
        Delegates weather forecast requests to the MCP client service,
        which handles communication with the weather API.
        
        Args:
            city (str): City name (e.g., 'London', 'New York')
            days (int): Number of days for forecast (1-5, default: 5)
            country_code (str): Optional country code (e.g., 'US', 'GB')
        
        Returns:
            str: Formatted weather forecast with emojis and details
        """
        return self.mcp_client.get_weather_forecast(city, days, country_code)
    
    def process_message(self, user_message: str) -> str:
        """
        Process user message and generate appropriate response.
        
        This is the main entry point for message processing. It:
        1. Adds the user message to conversation history
        2. Classifies the message type using TextProcessor
        3. Routes to appropriate handler based on message type
        4. Adds the response to conversation history
        5. Returns the generated response
        
        Args:
            user_message (str): The user's input message
        
        Returns:
            str: Generated response based on message type and content
        """
        # Add user message to conversation history for context
        self.add_message('user', user_message)
        
        # Determine message type and route to appropriate service
        # This classification determines which service handles the request
        message_type = self.text_processor.classify_message(user_message)
        
        # Route to appropriate handler based on message classification
        if message_type == 'exercise':
            response = self._handle_exercise_request(user_message)
        elif message_type == 'recipe':
            response = self._handle_recipe_request(user_message)
        elif message_type == 'weather':
            response = self._handle_weather_request(user_message)
        else:
            response = self._handle_general_conversation(user_message)
        
        # Add assistant response to conversation history
        self.add_message('assistant', response)
        
        return response
    
    def _handle_exercise_request(self, user_message: str) -> str:
        """
        Handle exercise-related requests.
        
        Extracts the exercise query from the user message and
        retrieves exercise recommendations. Includes error handling
        for cases where no exercises are found.
        
        Args:
            user_message (str): User's exercise request
        
        Returns:
            str: Exercise recommendations or error message
        """
        # Extract the specific exercise query from the user message
        query = self.text_processor.extract_exercise_query(user_message)
        
        # Get exercise recommendations from MCP client
        response = self.get_exercises(query)
        
        # Check if we got a valid response (not an error)
        if response and not response.startswith("Error:"):
            return response
        else:
            # Provide helpful guidance when no exercises are found
            return "I couldn't find specific exercises for that. Try asking for exercises for a specific body part like 'chest', 'legs', or 'arms'."
    
    def _handle_recipe_request(self, user_message: str) -> str:
        """
        Handle recipe-related requests.
        
        Extracts the recipe query from the user message and
        retrieves recipe recommendations. Includes error handling
        for cases where no recipes are found.
        
        Args:
            user_message (str): User's recipe request
        
        Returns:
            str: Recipe recommendations or error message
        """
        # Extract the specific recipe query from the user message
        query = self.text_processor.extract_recipe_query(user_message)
        
        # Get recipe recommendations from MCP client
        response = self.get_recipes(query)
        
        # Check if we got a valid response (not an error)
        if response and not response.startswith("Error:"):
            return response
        else:
            # Provide helpful guidance when no recipes are found
            return "I couldn't find recipes for that. Try asking for specific dishes like 'pasta', 'chicken', or 'vegetarian'."
    
    def _handle_weather_request(self, user_message: str) -> str:
        """
        Handle weather-related requests.
        
        Extracts the weather query from the user message and
        retrieves weather information. Includes error handling
        for cases where weather data cannot be retrieved.
        
        Args:
            user_message (str): User's weather request
        
        Returns:
            str: Weather information or error message
        """
        # Extract the specific weather query from the user message
        query = self.text_processor.extract_weather_query(user_message)
        
        # Check if the message mentions forecast
        message_lower = user_message.lower()
        is_forecast = any(word in message_lower for word in ['forecast', 'forecast', 'tomorrow', 'week', 'days'])
        
        if is_forecast:
            # Get weather forecast
            response = self.get_weather_forecast(query)
        else:
            # Get current weather
            response = self.get_weather(query)
        
        # Check if we got a valid response (not an error)
        if response and not response.startswith("Error:"):
            return response
        else:
            # Provide helpful guidance when weather data cannot be retrieved
            return f"I couldn't get weather information for '{query}'. Please try a different city or check the spelling."
    
    def _handle_general_conversation(self, user_message: str) -> str:
        """
        Handle general conversation using AI service.
        
        For non-exercise, non-recipe messages, this method uses the
        AI service to generate natural language responses. It includes
        conversation context to maintain coherent dialogue.
        
        Args:
            user_message (str): User's general message
        
        Returns:
            str: AI-generated response or error message
        """
        try:
            # Build conversation context from recent history
            context = self._build_conversation_context()
            
            # Generate AI response with context
            return self.ai_service.generate_response(user_message, context)
        except Exception as e:
            # Handle AI service errors gracefully
            return f"I'm having trouble processing your request right now. Error: {str(e)}"
    
    def _build_conversation_context(self) -> str:
        """
        Build context from conversation history for AI responses.
        
        Creates a context string that includes:
        - System prompt defining the AI's role
        - Recent conversation history for continuity
        - Instructions for the AI's behavior
        
        Returns:
            str: Formatted context string for AI service
        """
        # Define the AI's role and capabilities
        context = "You are a helpful AI assistant that can provide exercise recommendations and food recipes. "
        context += "You can also engage in general conversation. Be friendly and helpful.\n\n"
        
        # Add recent conversation history for context
        # Limit to last 6 messages (3 exchanges) to avoid token limits
        recent_history = self.conversation_history[-6:]
        for msg in recent_history:
            context += f"{msg['role'].title()}: {msg['content']}\n"
        
        return context 