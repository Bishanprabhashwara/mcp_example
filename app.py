from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import google.generativeai as genai
import requests
import json
import uuid
from datetime import datetime
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Configure Gemini AI
genai.configure(api_key=app.config['GOOGLE_API_KEY'])
model = genai.GenerativeModel('gemini-pro')

class ChatService:
    def __init__(self):
        self.conversation_history = []
    
    def add_message(self, role, content):
        self.conversation_history.append({
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_exercises(self, query):
        """Get exercises from RapidAPI ExerciseDB"""
        url = "https://exercisedb.p.rapidapi.com/exercises"
        headers = {
            "X-RapidAPI-Key": app.config['RAPIDAPI_KEY'],
            "X-RapidAPI-Host": app.config['RAPIDAPI_HOST']
        }
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                exercises = response.json()
                # Filter exercises based on query
                filtered_exercises = []
                query_lower = query.lower()
                
                for exercise in exercises[:20]:  # Limit to first 20 for performance
                    if (query_lower in exercise.get('name', '').lower() or 
                        query_lower in exercise.get('bodyPart', '').lower() or
                        query_lower in exercise.get('target', '').lower()):
                        filtered_exercises.append({
                            'name': exercise.get('name'),
                            'bodyPart': exercise.get('bodyPart'),
                            'target': exercise.get('target'),
                            'equipment': exercise.get('equipment'),
                            'gifUrl': exercise.get('gifUrl')
                        })
                
                return filtered_exercises[:5]  # Return top 5 matches
            else:
                return []
        except Exception as e:
            print(f"Error fetching exercises: {e}")
            return []
    
    def get_recipes(self, query):
        """Get recipes from Spoonacular API"""
        url = "https://api.spoonacular.com/recipes/complexSearch"
        params = {
            'apiKey': app.config['SPOONACULAR_API_KEY'],
            'query': query,
            'number': 5,
            'addRecipeInformation': True,
            'fillIngredients': True
        }
        
        try:
            response = requests.get(url, params=params)
            if response.status_code == 200:
                data = response.json()
                recipes = []
                
                for recipe in data.get('results', []):
                    recipes.append({
                        'title': recipe.get('title'),
                        'image': recipe.get('image'),
                        'readyInMinutes': recipe.get('readyInMinutes'),
                        'servings': recipe.get('servings'),
                        'summary': recipe.get('summary'),
                        'instructions': recipe.get('instructions'),
                        'ingredients': [ingredient.get('original') for ingredient in recipe.get('analyzedInstructions', [{}])[0].get('steps', [])]
                    })
                
                return recipes
            else:
                return []
        except Exception as e:
            print(f"Error fetching recipes: {e}")
            return []
    
    def process_message(self, user_message):
        """Process user message and generate response"""
        # Add user message to history
        self.add_message('user', user_message)
        
        # Check for specific commands
        if 'exercise' in user_message.lower() or 'workout' in user_message.lower():
            # Extract exercise-related keywords
            exercise_keywords = ['exercise', 'workout', 'training', 'fitness', 'gym']
            query = user_message.lower()
            for keyword in exercise_keywords:
                query = query.replace(keyword, '').strip()
            
            if not query:
                query = 'general'
            
            exercises = self.get_exercises(query)
            
            if exercises:
                response = "Here are some exercises that might help:\n\n"
                for i, exercise in enumerate(exercises, 1):
                    response += f"{i}. **{exercise['name']}**\n"
                    response += f"   - Body Part: {exercise['bodyPart']}\n"
                    response += f"   - Target: {exercise['target']}\n"
                    response += f"   - Equipment: {exercise['equipment']}\n\n"
            else:
                response = "I couldn't find specific exercises for that. Try asking for exercises for a specific body part like 'chest', 'legs', or 'arms'."
        
        elif 'recipe' in user_message.lower() or 'food' in user_message.lower() or 'cook' in user_message.lower():
            # Extract recipe-related keywords
            recipe_keywords = ['recipe', 'food', 'cook', 'dish', 'meal']
            query = user_message.lower()
            for keyword in recipe_keywords:
                query = query.replace(keyword, '').strip()
            
            if not query:
                query = 'pasta'
            
            recipes = self.get_recipes(query)
            
            if recipes:
                response = "Here are some delicious recipes:\n\n"
                for i, recipe in enumerate(recipes, 1):
                    response += f"{i}. **{recipe['title']}**\n"
                    response += f"   - Ready in: {recipe['readyInMinutes']} minutes\n"
                    response += f"   - Servings: {recipe['servings']}\n"
                    if recipe.get('summary'):
                        # Clean HTML tags from summary
                        import re
                        clean_summary = re.sub('<[^<]+?>', '', recipe['summary'])
                        response += f"   - {clean_summary[:100]}...\n"
                    response += "\n"
            else:
                response = "I couldn't find recipes for that. Try asking for specific dishes like 'pasta', 'chicken', or 'vegetarian'."
        
        else:
            # Use Gemini for general conversation
            try:
                # Create context with conversation history
                context = "You are a helpful AI assistant that can provide exercise recommendations and food recipes. "
                context += "You can also engage in general conversation. Be friendly and helpful.\n\n"
                
                # Add recent conversation history
                recent_history = self.conversation_history[-6:]  # Last 3 exchanges
                for msg in recent_history:
                    context += f"{msg['role'].title()}: {msg['content']}\n"
                
                context += f"User: {user_message}\nAssistant:"
                
                response = model.generate_content(context).text
            except Exception as e:
                response = f"I'm having trouble processing your request right now. Error: {str(e)}"
        
        # Add assistant response to history
        self.add_message('assistant', response)
        
        return response

# Initialize chat service
chat_service = ChatService()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    try:
        response = chat_service.process_message(user_message)
        return jsonify({
            'response': response,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/exercises', methods=['GET'])
def get_exercises():
    query = request.args.get('query', 'general')
    exercises = chat_service.get_exercises(query)
    return jsonify(exercises)

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    query = request.args.get('query', 'pasta')
    recipes = chat_service.get_recipes(query)
    return jsonify(recipes)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 