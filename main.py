#!/usr/bin/env python3
"""
Instagram AI Post Otomasyonu - Ana Uygulama
"""

import asyncio
import logging
from telegram_bot import TelegramBot
from mcp_server import app
import uvicorn
from multiprocessing import Process

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def run_telegram_bot():
    """Telegram bot'u çalıştırır"""
    try:
        bot = TelegramBot()
        bot.run()
    except Exception as e:
        logger.error(f"Telegram bot hatası: {e}")

def run_mcp_server():
    """MCP server'ı çalıştırır"""
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
    except Exception as e:
        logger.error(f"MCP server hatası: {e}")

def main():
    """Ana uygulama"""
    logger.info("🚀 Instagram AI Post Otomasyonu başlatılıyor...")
    
    # Telegram bot process
    bot_process = Process(target=run_telegram_bot)
    bot_process.start()
    logger.info("✅ Telegram bot başlatıldı")
    
    # MCP server process
    server_process = Process(target=run_mcp_server)
    server_process.start()
    logger.info("✅ MCP server başlatıldı")
    
    try:
        # Her iki process'i bekle
        bot_process.join()
        server_process.join()
    except KeyboardInterrupt:
        logger.info("🛑 Uygulama kapatılıyor...")
        bot_process.terminate()
        server_process.terminate()
        bot_process.join()
        server_process.join()
        logger.info("✅ Uygulama kapatıldı")

if __name__ == "__main__":
    main()
