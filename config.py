import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys
    RAPIDAPI_KEY = "b042c00903msh452f8d9988255e5p1267c1jsne1994e647932"
    RAPIDAPI_HOST = "exercisedb.p.rapidapi.com"
    SPOONACULAR_API_KEY = "5f60f152f40340f7a70451d8016de78a"
    GOOGLE_API_KEY = "AIzaSyCFIyqFFrWbIyJd0W1nbjWkoXwRSp7ObLA"
    
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # MCP Server Configuration
    MCP_SERVER_HOST = os.environ.get('MCP_SERVER_HOST') or 'localhost'
    MCP_SERVER_PORT = int(os.environ.get('MCP_SERVER_PORT') or 3000) 