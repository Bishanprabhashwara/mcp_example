import requests
from typing import List, Dict, Any
from app.config import Config

class ExerciseService:
    """Service for handling exercise-related operations."""
    
    def __init__(self):
        self.api_key = Config.RAPIDAPI_KEY
        self.api_host = Config.RAPIDAPI_HOST
        self.base_url = "https://exercisedb.p.rapidapi.com"
    
    def get_exercises(self, query: str) -> List[Dict[str, Any]]:
        """Get exercises from RapidAPI ExerciseDB."""
        try:
            url = f"{self.base_url}/exercises"
            headers = {
                "X-RapidAPI-Key": self.api_key,
                "X-RapidAPI-Host": self.api_host
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                exercises = response.json()
                return self._filter_exercises(exercises, query)
            else:
                print(f"Error fetching exercises: {response.status_code}")
                return []
                
        except requests.RequestException as e:
            print(f"Request error fetching exercises: {e}")
            return []
        except Exception as e:
            print(f"Error fetching exercises: {e}")
            return []
    
    def _filter_exercises(self, exercises: List[Dict], query: str) -> List[Dict[str, Any]]:
        """Filter exercises based on query."""
        filtered_exercises = []
        query_lower = query.lower()
        
        for exercise in exercises[:20]:  # Limit to first 20 for performance
            if self._matches_query(exercise, query_lower):
                filtered_exercises.append({
                    'name': exercise.get('name'),
                    'bodyPart': exercise.get('bodyPart'),
                    'target': exercise.get('target'),
                    'equipment': exercise.get('equipment'),
                    'gifUrl': exercise.get('gifUrl')
                })
        
        return filtered_exercises[:5]  # Return top 5 matches
    
    def _matches_query(self, exercise: Dict, query: str) -> bool:
        """Check if exercise matches the query."""
        name = exercise.get('name', '').lower()
        body_part = exercise.get('bodyPart', '').lower()
        target = exercise.get('target', '').lower()
        
        return (query in name or 
                query in body_part or 
                query in target)
    
    def get_exercise_by_id(self, exercise_id: str) -> Dict[str, Any]:
        """Get specific exercise by ID."""
        try:
            url = f"{self.base_url}/exercises/exercise/{exercise_id}"
            headers = {
                "X-RapidAPI-Key": self.api_key,
                "X-RapidAPI-Host": self.api_host
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                return {}
                
        except Exception as e:
            print(f"Error fetching exercise by ID: {e}")
            return {}
    
    def get_exercises_by_body_part(self, body_part: str) -> List[Dict[str, Any]]:
        """Get exercises for a specific body part."""
        try:
            url = f"{self.base_url}/exercises/bodyPart/{body_part}"
            headers = {
                "X-RapidAPI-Key": self.api_key,
                "X-RapidAPI-Host": self.api_host
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                exercises = response.json()
                return [{
                    'name': exercise.get('name'),
                    'bodyPart': exercise.get('bodyPart'),
                    'target': exercise.get('target'),
                    'equipment': exercise.get('equipment'),
                    'gifUrl': exercise.get('gifUrl')
                } for exercise in exercises[:5]]
            else:
                return []
                
        except Exception as e:
            print(f"Error fetching exercises by body part: {e}")
            return [] 