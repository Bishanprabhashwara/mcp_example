from typing import Dict, Any

def validate_chat_request(data: Dict[str, Any]) -> Dict[str, Any]:
    """Validate chat request data."""
    if not data:
        return {'valid': False, 'message': 'No data provided'}
    
    if 'message' not in data:
        return {'valid': False, 'message': 'Message field is required'}
    
    message = data.get('message', '').strip()
    
    if not message:
        return {'valid': False, 'message': 'Message cannot be empty'}
    
    if len(message) > 1000:
        return {'valid': False, 'message': 'Message too long (max 1000 characters)'}
    
    return {'valid': True, 'message': 'Valid request'}

def validate_exercise_query(query: str) -> Dict[str, Any]:
    """Validate exercise query parameters."""
    if not query or not query.strip():
        return {'valid': False, 'message': 'Query parameter is required'}
    
    if len(query) > 100:
        return {'valid': False, 'message': 'Query too long (max 100 characters)'}
    
    return {'valid': True, 'message': 'Valid query'}

def validate_recipe_query(query: str) -> Dict[str, Any]:
    """Validate recipe query parameters."""
    if not query or not query.strip():
        return {'valid': False, 'message': 'Query parameter is required'}
    
    if len(query) > 100:
        return {'valid': False, 'message': 'Query too long (max 100 characters)'}
    
    return {'valid': True, 'message': 'Valid query'}

def sanitize_input(text: str) -> str:
    """Sanitize user input to prevent injection attacks."""
    if not text:
        return ""
    
    # Remove potentially dangerous characters
    import re
    sanitized = re.sub(r'[<>"\']', '', text)
    
    # Limit length
    return sanitized[:1000]

def validate_api_key(api_key: str) -> bool:
    """Validate API key format."""
    if not api_key:
        return False
    
    # Basic validation - check if it's not a placeholder
    placeholder_keys = ['your-api-key-here', 'api-key', 'key', '']
    return api_key not in placeholder_keys and len(api_key) > 10 