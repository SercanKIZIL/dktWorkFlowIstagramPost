import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    
    # OpenAI
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # Instagram
    INSTAGRAM_ACCESS_TOKEN = os.getenv('INSTAGRAM_ACCESS_TOKEN')
    INSTAGRAM_APP_ID = os.getenv('INSTAGRAM_APP_ID')
    INSTAGRAM_APP_SECRET = os.getenv('INSTAGRAM_APP_SECRET')
    
    # MCP Server
    MCP_SERVER_URL = os.getenv('MCP_SERVER_URL', 'http://localhost:8000')
    
    # AI Settings
    AI_MODEL = "gpt-4"
    MAX_TOKENS = 1000
    TEMPERATURE = 0.7
    
    # Bing Image Creator
    BING_API_KEY = os.getenv('BING_API_KEY')
    BING_ENDPOINT = "https://api.bing.microsoft.com/v7.0/images/search"