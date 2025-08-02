#!/usr/bin/env python3
"""
Debug script to test the exact response format from the services
"""

import requests
import json

def test_exercise_service():
    """Test the exercise service directly"""
    print("Testing Exercise Service...")
    
    # Test the API directly
    url = "https://exercisedb.p.rapidapi.com/exercises"
    headers = {
        "X-RapidAPI-Key": "b042c00903msh452f8d9988255e5p1267c1jsne1994e647932",
        "X-RapidAPI-Host": "exercisedb.p.rapidapi.com"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            exercises = response.json()
            
            # Find chest exercises
            chest_exercises = []
            for exercise in exercises[:20]:
                if 'chest' in exercise.get('bodyPart', '').lower():
                    chest_exercises.append({
                        'name': exercise.get('name'),
                        'bodyPart': exercise.get('bodyPart'),
                        'target': exercise.get('target'),
                        'equipment': exercise.get('equipment'),
                        'gifUrl': exercise.get('gifUrl')
                    })
                    if len(chest_exercises) >= 3:
                        break
            
            print(f"Found {len(chest_exercises)} chest exercises:")
            for i, exercise in enumerate(chest_exercises, 1):
                print(f"\n{i}. {exercise['name']}")
                print(f"   Body Part: {exercise['bodyPart']}")
                print(f"   Target: {exercise['target']}")
                print(f"   Equipment: {exercise['equipment']}")
                print(f"   GIF URL: {exercise['gifUrl']}")
                print(f"   GIF URL length: {len(exercise['gifUrl']) if exercise['gifUrl'] else 0}")
                
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

def test_recipe_service():
    """Test the recipe service directly"""
    print("\n\nTesting Recipe Service...")
    
    # Test the API directly
    url = "https://api.spoonacular.com/recipes/complexSearch"
    params = {
        "apiKey": "5f60f152f40340f7a70451d8016de78a",
        "query": "pasta",
        "number": 3,
        "addRecipeInformation": True
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            recipes = data.get('results', [])
            
            print(f"Found {len(recipes)} pasta recipes:")
            for i, recipe in enumerate(recipes, 1):
                print(f"\n{i}. {recipe['title']}")
                print(f"   Image URL: {recipe.get('image')}")
                print(f"   Image URL length: {len(recipe.get('image', ''))}")
                print(f"   Ready in: {recipe.get('readyInMinutes')} minutes")
                print(f"   Servings: {recipe.get('servings')}")
                
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_exercise_service()
    test_recipe_service() 