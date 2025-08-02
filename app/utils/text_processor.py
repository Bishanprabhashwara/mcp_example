"""
Text Processor Utility
=====================

This module contains the TextProcessor class, which provides utilities for
processing, classifying, and formatting text in the AI Chat Assistant application.

The TextProcessor handles:
- Message classification (exercise, recipe, general)
- Query extraction from user messages
- Response formatting for exercises and recipes
- Text cleaning and normalization
- Keyword extraction

Key Features:
- Intelligent message classification using keyword matching
- Query extraction with word boundary awareness
- Consistent response formatting
- Text cleaning and normalization
- Stop word removal for keyword extraction

Architecture:
- Utility Class Pattern
- Keyword-based classification
- Regular expression processing
- Text formatting and cleaning

Use Cases:
- Classifying user intent from chat messages
- Extracting search queries from natural language
- Formatting API responses for frontend display
- Cleaning and normalizing text input

Author: AI Assistant
Date: 2025
"""

from typing import List, Dict, Any

class TextProcessor:
    """
    Utility class for processing and formatting text.
    
    This class provides methods for analyzing user messages, extracting
    relevant queries, and formatting responses for the chat interface.
    It uses keyword-based classification to determine user intent and
    extracts clean search queries from natural language input.
    
    The processor supports three main message types:
    1. Exercise requests - for workout and fitness queries
    2. Recipe requests - for food and cooking queries
    3. General conversation - for everything else
    
    Attributes:
        exercise_keywords (list): Keywords that indicate exercise-related requests
        recipe_keywords (list): Keywords that indicate recipe-related requests
    """
    
    def __init__(self):
        """
        Initialize the TextProcessor with classification keywords.
        
        Sets up keyword lists for identifying user intent in messages.
        These keywords are used to classify whether a user is asking for
        exercises, recipes, or general conversation.
        """
        # Keywords that indicate exercise-related requests
        # These help classify messages as exercise queries
        self.exercise_keywords = [
            'exercise', 'exercises', 'workout', 'training', 
            'fitness', 'gym', 'muscle', 'strength'
        ]
        
        # Keywords that indicate recipe-related requests
        # These help classify messages as recipe queries
        self.recipe_keywords = [
            'recipe', 'recipes', 'food', 'cook', 'dish', 
            'meal', 'ingredient', 'cuisine'
        ]
        
        # Keywords that indicate weather-related requests
        # These help classify messages as weather queries
        self.weather_keywords = [
            'weather', 'temperature', 'forecast', 'climate', 
            'hot', 'cold', 'rain', 'sunny', 'cloudy', 'wind'
        ]
    
    def classify_message(self, message: str) -> str:
        """
        Classify message type based on keywords.
        
        Analyzes the user's message to determine whether they're asking for
        exercises, recipes, or general conversation. Uses keyword matching
        to identify intent.
        
        Args:
            message (str): User's input message
        
        Returns:
            str: Message type ('exercise', 'recipe', or 'general')
        
        Classification Logic:
            - Checks for exercise keywords first (higher priority)
            - Checks for recipe keywords if no exercise keywords found
            - Returns 'general' if no specific keywords found
        """
        # Convert to lowercase for case-insensitive matching
        message_lower = message.lower()
        
        # Check for exercise-related keywords
        # Exercise requests take priority over recipe requests
        if any(keyword in message_lower for keyword in self.exercise_keywords):
            return 'exercise'
        
        # Check for recipe-related keywords
        # Only if no exercise keywords were found
        if any(keyword in message_lower for keyword in self.recipe_keywords):
            return 'recipe'
        
        # Check for weather-related keywords
        # Only if no exercise or recipe keywords were found
        if any(keyword in message_lower for keyword in self.weather_keywords):
            return 'weather'
        
        # Default to general conversation if no specific keywords found
        return 'general'
    
    def extract_exercise_query(self, message: str) -> str:
        """
        Extract exercise-related query from message.
        
        Removes exercise-related keywords and common words from the user's
        message to extract a clean search query for the exercise database.
        Uses word boundaries to ensure accurate keyword removal.
        
        Args:
            message (str): User's exercise request message
        
        Returns:
            str: Clean exercise search query (e.g., 'chest', 'legs', 'arms')
        
        Process:
            1. Convert message to lowercase
            2. Remove exercise keywords using word boundaries
            3. Remove common words using word boundaries
            4. Clean up whitespace
            5. Return cleaned query or 'general' as fallback
        """
        query = message.lower()
        
        # Remove exercise-related keywords with word boundaries
        # Word boundaries ensure we don't remove parts of other words
        import re
        for keyword in self.exercise_keywords:
            query = re.sub(r'\b' + re.escape(keyword) + r'\b', '', query).strip()
        
        # Remove common words with word boundaries
        # These words don't add meaning to the search query
        common_words = ['show', 'me', 'some', 'give', 'i', 'need', 'want', 'get', 'for']
        for word in common_words:
            query = re.sub(r'\b' + re.escape(word) + r'\b', '', query).strip()
        
        # Clean up extra whitespace and normalize
        query = ' '.join(query.split())
        
        # Return cleaned query or fallback to 'general'
        return query if query else 'general'
    
    def extract_recipe_query(self, message: str) -> str:
        """
        Extract recipe-related query from message.
        
        Removes recipe-related keywords and common words from the user's
        message to extract a clean search query for the recipe database.
        Uses word boundaries to ensure accurate keyword removal.
        
        Args:
            message (str): User's recipe request message
        
        Returns:
            str: Clean recipe search query (e.g., 'pasta', 'chicken', 'vegetarian')
        
        Process:
            1. Convert message to lowercase
            2. Remove recipe keywords using word boundaries
            3. Remove common words using word boundaries
            4. Clean up whitespace
            5. Return cleaned query or 'pasta' as fallback
        """
        query = message.lower()
        
        # Remove recipe-related keywords with word boundaries
        # Word boundaries ensure we don't remove parts of other words
        import re
        for keyword in self.recipe_keywords:
            query = re.sub(r'\b' + re.escape(keyword) + r'\b', '', query).strip()
        
        # Remove common words with word boundaries
        # These words don't add meaning to the search query
        common_words = ['show', 'me', 'some', 'give', 'i', 'need', 'want', 'get', 'for']
        for word in common_words:
            query = re.sub(r'\b' + re.escape(word) + r'\b', '', query).strip()
        
        # Clean up extra whitespace and normalize
        query = ' '.join(query.split())
        
        # Return cleaned query or fallback to 'pasta'
        return query if query else 'pasta'
    
    def extract_weather_query(self, message: str) -> str:
        """
        Extract weather-related query from message.
        
        Removes weather-related keywords and common words from the user's
        message to extract a clean search query for the weather service.
        Uses word boundaries to ensure accurate keyword removal.
        
        Args:
            message (str): User's weather request message
        
        Returns:
            str: Clean weather search query (e.g., 'London', 'New York', 'Tokyo')
        
        Process:
            1. Convert message to lowercase
            2. Remove weather keywords using word boundaries
            3. Remove common words using word boundaries
            4. Clean up whitespace
            5. Return cleaned query or 'London' as fallback
        """
        query = message.lower()
        
        # Remove weather-related keywords with word boundaries
        # Word boundaries ensure we don't remove parts of other words
        import re
        for keyword in self.weather_keywords:
            query = re.sub(r'\b' + re.escape(keyword) + r'\b', '', query).strip()
        
        # Remove common words with word boundaries
        # These words don't add meaning to the search query
        common_words = ['show', 'me', 'some', 'give', 'i', 'need', 'want', 'get', 'for', 'in', 'the', 'what', 'is', 'of']
        for word in common_words:
            query = re.sub(r'\b' + re.escape(word) + r'\b', '', query).strip()
        
        # Clean up extra whitespace and normalize
        query = ' '.join(query.split())
        
        # Return cleaned query or fallback to 'London'
        return query if query else 'London'
    
    def format_exercise_response(self, exercises: List[Dict[str, Any]]) -> str:
        """
        Format exercise data into a readable response.
        
        Takes raw exercise data from the API and formats it into a
        user-friendly response with consistent formatting for the
        chat interface.
        
        Args:
            exercises (List[Dict]): List of exercise dictionaries from API
        
        Returns:
            str: Formatted exercise response for display
        
        Format:
            - Numbered list of exercises
            - Exercise name in bold
            - Body part, target muscle, equipment details
            - Clean, readable structure
        """
        if not exercises:
            return "No exercises found for your query."
        
        # Start with header
        response = "Here are some exercises that might help:\n\n"
        
        # Format each exercise with details
        for i, exercise in enumerate(exercises, 1):
            response += f"{i}. **{exercise['name']}**\n"
            response += f"   - Body Part: {exercise['bodyPart']}\n"
            response += f"   - Target: {exercise['target']}\n"
            response += f"   - Equipment: {exercise['equipment']}\n\n"
        
        return response
    
    def format_recipe_response(self, recipes: List[Dict[str, Any]]) -> str:
        """
        Format recipe data into a readable response.
        
        Takes raw recipe data from the API and formats it into a
        user-friendly response with consistent formatting for the
        chat interface.
        
        Args:
            recipes (List[Dict]): List of recipe dictionaries from API
        
        Returns:
            str: Formatted recipe response for display
        
        Format:
            - Numbered list of recipes
            - Recipe title in bold
            - Cooking time and servings
            - Truncated summary for readability
            - Clean, readable structure
        """
        if not recipes:
            return "No recipes found for your query."
        
        # Start with header
        response = "Here are some delicious recipes:\n\n"
        
        # Format each recipe with details
        for i, recipe in enumerate(recipes, 1):
            response += f"{i}. **{recipe['title']}**\n"
            response += f"   - Ready in: {recipe['readyInMinutes']} minutes\n"
            response += f"   - Servings: {recipe['servings']}\n"
            
            # Include summary if available (truncated for readability)
            if recipe.get('summary'):
                summary = recipe['summary'][:100] + "..." if len(recipe['summary']) > 100 else recipe['summary']
                response += f"   - {summary}\n"
            
            response += "\n"
        
        return response
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text.
        
        Removes extra whitespace, special characters, and normalizes
        text for consistent processing. Useful for cleaning user input
        before processing.
        
        Args:
            text (str): Raw text to clean
        
        Returns:
            str: Cleaned and normalized text
        
        Process:
            1. Remove extra whitespace
            2. Remove special characters (keep alphanumeric, spaces, basic punctuation)
            3. Strip leading/trailing whitespace
        """
        if not text:
            return ""
        
        # Remove extra whitespace and normalize
        text = ' '.join(text.split())
        
        # Remove special characters that might cause issues
        # Keep alphanumeric characters, spaces, hyphens, commas, periods, exclamation, question marks
        import re
        text = re.sub(r'[^\w\s\-.,!?]', '', text)
        
        return text.strip()
    
    def extract_keywords(self, text: str) -> List[str]:
        """
        Extract keywords from text.
        
        Performs simple keyword extraction by removing stop words and
        short words. Returns a list of unique keywords that could be
        useful for search or classification.
        
        Args:
            text (str): Text to extract keywords from
        
        Returns:
            List[str]: List of unique keywords
        
        Process:
            1. Split text into words
            2. Convert to lowercase
            3. Remove stop words
            4. Remove words shorter than 3 characters
            5. Remove duplicates
        """
        if not text:
            return []
        
        # Split text into words and convert to lowercase
        words = text.lower().split()
        
        # Define common stop words to remove
        # These words don't add meaningful information
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 
            'to', 'for', 'of', 'with', 'by'
        }
        
        # Filter out stop words and short words
        keywords = [word for word in words if word not in stop_words and len(word) > 2]
        
        # Remove duplicates and return
        return list(set(keywords)) 