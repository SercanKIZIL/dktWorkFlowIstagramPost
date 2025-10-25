#!/usr/bin/env python3
"""
Kurulum scripti
"""

import os
import subprocess
import sys

def install_requirements():
    """Gerekli paketleri yükler"""
    print("📦 Gerekli paketler yükleniyor...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Paketler başarıyla yüklendi")
    except subprocess.CalledProcessError as e:
        print(f"❌ Paket yükleme hatası: {e}")
        return False
    return True

def create_env_file():
    """Environment dosyası oluşturur"""
    env_file = ".env"
    if not os.path.exists(env_file):
        print("📝 .env dosyası oluşturuluyor...")
        with open(env_file, "w") as f:
            f.write("""# Telegram Bot
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here

# OpenAI
OPENAI_API_KEY=your_openai_api_key_here

# Instagram
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token_here
INSTAGRAM_APP_ID=your_instagram_app_id_here
INSTAGRAM_APP_SECRET=your_instagram_app_secret_here

# MCP Server
MCP_SERVER_URL=http://localhost:8000
""")
        print("✅ .env dosyası oluşturuldu")
        print("⚠️  Lütfen .env dosyasındaki değerleri doldurun!")
    else:
        print("✅ .env dosyası zaten mevcut")

def check_dependencies():
    """Bağımlılıkları kontrol eder"""
    print("🔍 Bağımlılıklar kontrol ediliyor...")
    
    # Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ gerekli")
        return False
    
    # Required files
    required_files = ["requirements.txt", "config.py", "ai_service.py", "telegram_bot.py"]
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ {file} dosyası bulunamadı")
            return False
    
    print("✅ Tüm bağımlılıklar mevcut")
    return True

def main():
    """Ana kurulum"""
    print("🚀 Instagram AI Post Otomasyonu Kurulumu")
    print("=" * 50)
    
    # Bağımlılık kontrolü
    if not check_dependencies():
        print("❌ Kurulum başarısız")
        return
    
    # Paket yükleme
    if not install_requirements():
        print("❌ Kurulum başarısız")
        return
    
    # Environment dosyası
    create_env_file()
    
    print("\n🎉 Kurulum tamamlandı!")
    print("\n📋 Sonraki adımlar:")
    print("1. .env dosyasındaki değerleri doldurun")
    print("2. Telegram bot token alın")
    print("3. OpenAI API key alın")
    print("4. Instagram API credentials alın")
    print("5. python main.py ile uygulamayı başlatın")
    
    print("\n🔗 Faydalı linkler:")
    print("- Telegram Bot: https://t.me/BotFather")
    print("- OpenAI: https://platform.openai.com/")
    print("- Instagram API: https://developers.facebook.com/")

if __name__ == "__main__":
    main()
