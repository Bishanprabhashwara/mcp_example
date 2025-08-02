import google.generativeai as genai
from typing import Optional
from app.config import Config

class AIService:
    """Service for handling AI-related operations using Google Gemini."""
    
    def __init__(self):
        self.api_key = Config.GOOGLE_API_KEY
        self._configure_gemini()
        self.model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')
    
    def _configure_gemini(self) -> None:
        """Configure Gemini AI with API key."""
        try:
            genai.configure(api_key=self.api_key)
        except Exception as e:
            print(f"Error configuring Gemini: {e}")
    
    def generate_response(self, user_message: str, context: str = "") -> str:
        """Generate AI response using Gemini."""
        try:
            # Build the full prompt
            prompt = self._build_prompt(user_message, context)
            
            # Generate response
            response = self.model.generate_content(prompt)
            
            if response and response.text:
                return response.text
            else:
                return "I'm sorry, I couldn't generate a response at the moment."
                
        except Exception as e:
            print(f"Error generating AI response: {e}")
            return f"I'm having trouble processing your request right now. Error: {str(e)}"
    
    def _build_prompt(self, user_message: str, context: str = "") -> str:
        """Build the prompt for AI generation."""
        base_prompt = "You are a helpful AI assistant that can provide exercise recommendations and food recipes. "
        base_prompt += "You can also engage in general conversation. Be friendly and helpful.\n\n"
        
        if context:
            base_prompt += f"Context:\n{context}\n\n"
        
        base_prompt += f"User: {user_message}\nAssistant:"
        
        return base_prompt
    
    def generate_workout_plan(self, fitness_level: str, goals: str, duration: str = "30 minutes") -> str:
        """Generate a personalized workout plan."""
        try:
            prompt = f"""
Generate a personalized workout plan with the following details:
- Fitness Level: {fitness_level}
- Goals: {goals}
- Duration: {duration}

Please provide a structured workout plan including:
1. Warm-up exercises
2. Main workout with specific exercises, sets, and reps
3. Cool-down exercises
4. Tips and recommendations

Format the response in a clear, easy-to-follow structure.
"""
            
            response = self.model.generate_content(prompt)
            
            if response and response.text:
                return response.text
            else:
                return "I couldn't generate a workout plan at the moment."
                
        except Exception as e:
            print(f"Error generating workout plan: {e}")
            return f"Error generating workout plan: {str(e)}"
    
    def generate_nutrition_advice(self, query: str) -> str:
        """Generate nutrition advice."""
        try:
            prompt = f"""
You are a nutrition expert. Provide helpful nutrition advice for the following query:
"{query}"

Please provide:
1. General nutrition guidance
2. Specific recommendations
3. Tips for implementation
4. Any relevant warnings or considerations

Keep the response informative but concise.
"""
            
            response = self.model.generate_content(prompt)
            
            if response and response.text:
                return response.text
            else:
                return "I couldn't generate nutrition advice at the moment."
                
        except Exception as e:
            print(f"Error generating nutrition advice: {e}")
            return f"Error generating nutrition advice: {str(e)}"
    
    def is_api_configured(self) -> bool:
        """Check if the AI API is properly configured."""
        return bool(self.api_key and self.api_key != "your-api-key-here") 