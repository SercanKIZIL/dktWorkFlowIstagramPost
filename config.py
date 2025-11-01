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
    AI_PROVIDER = os.getenv('AI_PROVIDER', 'xai')  # 'openai', 'ollama', 'groq', 'xai', 'huggingface'
    AI_MODEL = os.getenv('AI_MODEL', 'llama-3.3-70b-versatile')  # Groq: llama-3.3-70b-versatile, llama-3.1-8b-instant, xAI: grok-4-latest, OpenAI: gpt-4
    MAX_TOKENS = 1500
    TEMPERATURE = 0.4
    
    # xAI Settings (Grok - Ücretsiz/Çok ucuz - Cloud)
    XAI_API_KEY = os.getenv('XAI_API_KEY')
    
    # Groq Settings (Ücretsiz/Çok ucuz - Cloud)
    GROQ_API_KEY = os.getenv('GROQ_API_KEY')
    
    # Ollama Settings (Ücretsiz - Local)
    OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    
    # Hugging Face Settings (Ücretsiz - Cloud, limitli)
    HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY')
    
    # Image Generation Settings
    IMAGE_PROVIDER = os.getenv('IMAGE_PROVIDER', 'huggingface')  # 'huggingface', 'bing', 'stable_diffusion'
    
    # Bing Image Creator
    BING_API_KEY = os.getenv('BING_API_KEY')
    BING_ENDPOINT = "https://api.bing.microsoft.com/v7.0/images/search"
    
    # Hugging Face (Ücretsiz görsel üretimi)
    HUGGINGFACE_IMAGE_MODEL = os.getenv('HUGGINGFACE_IMAGE_MODEL', 'stabilityai/stable-diffusion-2-1')
    
    # Stable Diffusion (Local - Ücretsiz ve Limitsiz)
    STABLE_DIFFUSION_URL = os.getenv('STABLE_DIFFUSION_URL', 'http://localhost:7860')

    # PEXELS API Key
    PEXELS_API_KEY = os.getenv('PEXELS_API_KEY')