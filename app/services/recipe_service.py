import requests
import re
from typing import List, Dict, Any
from app.config import Config

class RecipeService:
    """Service for handling recipe-related operations."""
    
    def __init__(self):
        self.api_key = Config.SPOONACULAR_API_KEY
        self.base_url = "https://api.spoonacular.com/recipes"
    
    def get_recipes(self, query: str) -> List[Dict[str, Any]]:
        """Get recipes from Spoonacular API."""
        try:
            url = f"{self.base_url}/complexSearch"
            params = {
                'apiKey': self.api_key,
                'query': query,
                'number': 5,
                'addRecipeInformation': True,
                'fillIngredients': True
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._process_recipes(data.get('results', []))
            else:
                print(f"Error fetching recipes: {response.status_code}")
                return []
                
        except requests.RequestException as e:
            print(f"Request error fetching recipes: {e}")
            return []
        except Exception as e:
            print(f"Error fetching recipes: {e}")
            return []
    
    def _process_recipes(self, recipes: List[Dict]) -> List[Dict[str, Any]]:
        """Process and clean recipe data."""
        processed_recipes = []
        
        for recipe in recipes:
            processed_recipe = {
                'title': recipe.get('title'),
                'image': recipe.get('image'),
                'readyInMinutes': recipe.get('readyInMinutes'),
                'servings': recipe.get('servings'),
                'summary': self._clean_html(recipe.get('summary', '')),
                'instructions': recipe.get('instructions'),
                'ingredients': self._extract_ingredients(recipe)
            }
            processed_recipes.append(processed_recipe)
        
        return processed_recipes
    
    def _clean_html(self, html_text: str) -> str:
        """Remove HTML tags from text."""
        if not html_text:
            return ""
        return re.sub('<[^<]+?>', '', html_text)
    
    def _extract_ingredients(self, recipe: Dict) -> List[str]:
        """Extract ingredients from recipe data."""
        ingredients = []
        
        # Try to get ingredients from analyzed instructions
        analyzed_instructions = recipe.get('analyzedInstructions', [])
        if analyzed_instructions:
            steps = analyzed_instructions[0].get('steps', [])
            for step in steps:
                for ingredient in step.get('ingredients', []):
                    ingredients.append(ingredient.get('original', ''))
        
        # If no ingredients found, try extended ingredients
        if not ingredients:
            extended_ingredients = recipe.get('extendedIngredients', [])
            for ingredient in extended_ingredients:
                ingredients.append(ingredient.get('original', ''))
        
        return ingredients[:10]  # Limit to 10 ingredients
    
    def get_recipe_by_id(self, recipe_id: int) -> Dict[str, Any]:
        """Get specific recipe by ID."""
        try:
            url = f"{self.base_url}/{recipe_id}/information"
            params = {
                'apiKey': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                recipe = response.json()
                return self._process_single_recipe(recipe)
            else:
                return {}
                
        except Exception as e:
            print(f"Error fetching recipe by ID: {e}")
            return {}
    
    def _process_single_recipe(self, recipe: Dict) -> Dict[str, Any]:
        """Process a single recipe."""
        return {
            'title': recipe.get('title'),
            'image': recipe.get('image'),
            'readyInMinutes': recipe.get('readyInMinutes'),
            'servings': recipe.get('servings'),
            'summary': self._clean_html(recipe.get('summary', '')),
            'instructions': recipe.get('instructions'),
            'ingredients': self._extract_ingredients(recipe)
        }
    
    def search_recipes_by_ingredients(self, ingredients: List[str]) -> List[Dict[str, Any]]:
        """Search recipes by ingredients."""
        try:
            url = f"{self.base_url}/findByIngredients"
            params = {
                'apiKey': self.api_key,
                'ingredients': ','.join(ingredients),
                'number': 5,
                'ranking': 2  # Maximize used ingredients
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                recipes = response.json()
                return [{
                    'title': recipe.get('title'),
                    'image': recipe.get('image'),
                    'usedIngredientCount': recipe.get('usedIngredientCount'),
                    'missedIngredientCount': recipe.get('missedIngredientCount')
                } for recipe in recipes]
            else:
                return []
                
        except Exception as e:
            print(f"Error searching recipes by ingredients: {e}")
            return [] 