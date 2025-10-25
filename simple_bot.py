#!/usr/bin/env python3
"""
Basit Telegram Bot - OpenAI olmadan test için
"""

import asyncio
import logging
import io
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from config import Config

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleTelegramBot:
    def __init__(self):
        self.user_sessions = {}  # Kullanıcı oturumları
        
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Bot başlatma komutu"""
        user_id = update.effective_user.id
        self.user_sessions[user_id] = {
            'state': 'waiting_for_idea',
            'current_idea': None,
            'content': None,
            'image_url': None
        }
        
        welcome_message = """
🎯 **Dil Konuşma Terapisti Instagram AI Asistanı**

Merhaba! Ben senin Instagram post içeriklerini üretmek için buradayım.

📝 **Nasıl çalışır:**
1. Bir fikir paylaş
2. AI içerik + görsel üretsin
3. İçeriği gözden geçir
4. Uygunsa Instagram'a paylaş

💡 **Örnek fikirler:**
• Çocuklarda dil gelişimi
• Konuşma terapisi egzersizleri
• Ailelere öneriler
• Terapi süreçleri

Bir fikir paylaşmaya başla! 🚀
        """
        
        await update.message.reply_text(welcome_message, parse_mode='Markdown')
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Gelen mesajları işler"""
        user_id = update.effective_user.id
        message_text = update.message.text
        
        if user_id not in self.user_sessions:
            await self.start_command(update, context)
            return
            
        session = self.user_sessions[user_id]
        
        if session['state'] == 'waiting_for_idea':
            await self.process_idea(update, context, message_text)
    
    async def process_idea(self, update: Update, context: ContextTypes.DEFAULT_TYPE, idea: str):
        """Fikri işler ve basit içerik üretir"""
        user_id = update.effective_user.id
        session = self.user_sessions[user_id]
        
        # Loading mesajı
        loading_msg = await update.message.reply_text("🤖 İçerik ve görsel üretiliyor... Lütfen bekleyin.")
        
        # Basit içerik üretimi (OpenAI olmadan)
        content = self.generate_simple_content(idea)
        image_url = self.generate_simple_image_url(idea)
        
        session['current_idea'] = idea
        session['content'] = content
        session['image_url'] = image_url
        session['state'] = 'reviewing_content'
        
        # Görsel gönder
        try:
            await update.message.reply_photo(
                photo=image_url,
                caption=f"🎨 **Oluşturulan Görsel:**\n\n{idea}"
            )
        except Exception as e:
            logger.error(f"Görsel gönderilemedi: {e}")
            await update.message.reply_text(f"🎨 Görsel: {image_url}")
        
        # İçeriği göster
        content_preview = content[:500] + "..." if len(content) > 500 else content
        
        keyboard = [
            [
                InlineKeyboardButton("🎨 Yeni Görsel", callback_data="new_image"),
                InlineKeyboardButton("📝 Yeni İçerik", callback_data="regenerate")
            ],
            [
                InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve"),
                InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await loading_msg.edit_text(
            f"📝 **Üretilen İçerik:**\n\n{content_preview}\n\n"
            f"Bu içerik uygun mu?",
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    
    def generate_simple_content(self, idea: str) -> str:
        """Basit içerik üretir (OpenAI olmadan)"""
        templates = [
            f"🎯 {idea}\n\nBu konuda aileler için önemli bilgiler:\n\n• Erken müdahale çok önemli\n• Sabırlı olun ve destekleyin\n• Profesyonel yardım alın\n\n#dilgelişimi #terapi #aile #çocuk",
            
            f"💡 {idea}\n\nDil konuşma terapisi sürecinde:\n\n• Çocuğunuzu dinleyin\n• Sabırlı olun\n• Oyunla öğretin\n• Uzman desteği alın\n\n#konuşmaterapisi #dilgelişimi #çocuk #aile",
            
            f"🌟 {idea}\n\nAilelere öneriler:\n\n• Günlük rutinler oluşturun\n• Kitap okuyun\n• Şarkı söyleyin\n• Oyun oynayın\n\n#dilgelişimi #aile #çocuk #terapi"
        ]
        
        # Basit seçim algoritması
        import random
        return random.choice(templates)
    
    def generate_simple_image_url(self, idea: str) -> str:
        """Basit görsel URL'i üretir (placeholder)"""
        # Placeholder görseller - gerçek implementasyonda DALL·E veya Unsplash kullanılabilir
        image_urls = [
            "https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?w=800",  # Çocuk
            "https://images.unsplash.com/photo-1516627145497-ae6968895b74?w=800",  # Kitap
            "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800",  # Eğitim
            "https://images.unsplash.com/photo-1517486808906-6ca8b3f04846?w=800",  # Terapi
            "https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?w=800",  # Dil
        ]
        
        # Fikre göre uygun görsel seç (basit keyword matching)
        idea_lower = idea.lower()
        if 'çocuk' in idea_lower or 'dil' in idea_lower:
            return image_urls[0]
        elif 'kitap' in idea_lower or 'okuma' in idea_lower:
            return image_urls[1]
        elif 'egzersiz' in idea_lower or 'terapi' in idea_lower:
            return image_urls[3]
        else:
            return random.choice(image_urls)
    
    async def handle_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Buton tıklamalarını işler"""
        query = update.callback_query
        user_id = query.from_user.id
        
        if user_id not in self.user_sessions:
            await query.answer("Oturum bulunamadı. /start ile başlayın.")
            return
            
        session = self.user_sessions[user_id]
        
        if query.data == "approve":
            await self.approve_content(query, session)
        elif query.data == "reject":
            await self.reject_content(query, session)
        elif query.data == "regenerate":
            await self.regenerate_content(query, session)
        elif query.data == "new_image":
            await self.generate_new_image(query, session)
    
    async def approve_content(self, query, session):
        """İçeriği onaylar"""
        await query.answer("📤 Instagram'a paylaşılıyor...")
        
        # Simüle edilmiş paylaşım
        await query.edit_message_text(
            "✅ **Başarılı!**\n\n"
            f"Post Instagram'da paylaşıldı!\n"
            f"📸 Görsel: {session['image_url']}\n"
            f"📝 İçerik: {session['content'][:50]}...\n\n"
            f"URL: https://instagram.com/p/simulated_post/\n\n"
            "Yeni bir fikir paylaşmak için /start yazın.",
            parse_mode='Markdown'
        )
        
        # Oturumu temizle
        if query.from_user.id in self.user_sessions:
            del self.user_sessions[query.from_user.id]
    
    async def reject_content(self, query, session):
        """İçeriği reddeder"""
        await query.edit_message_text(
            "❌ İçerik reddedildi.\n\n"
            "Yeni bir fikir paylaşmak için /start yazın."
        )
        
        # Oturumu temizle
        if query.from_user.id in self.user_sessions:
            del self.user_sessions[query.from_user.id]
    
    async def regenerate_content(self, query, session):
        """İçeriği yeniden üretir"""
        await query.answer("🔄 Yeniden üretiliyor...")
        
        # Yeni içerik üret
        content = self.generate_simple_content(session['current_idea'])
        session['content'] = content
        
        content_preview = content[:500] + "..." if len(content) > 500 else content
        
        keyboard = [
            [
                InlineKeyboardButton("🎨 Yeni Görsel", callback_data="new_image"),
                InlineKeyboardButton("📝 Yeni İçerik", callback_data="regenerate")
            ],
            [
                InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve"),
                InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            f"📝 **Yeniden Üretilen İçerik:**\n\n{content_preview}\n\n"
            f"Bu içerik uygun mu?",
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    
    async def generate_new_image(self, query, session):
        """Yeni görsel üretir"""
        await query.answer("🎨 Yeni görsel üretiliyor...")
        
        # Yeni görsel URL üret
        new_image_url = self.generate_simple_image_url(session['current_idea'])
        session['image_url'] = new_image_url
        
        # Yeni görsel gönder
        try:
            await query.message.reply_photo(
                photo=new_image_url,
                caption=f"🎨 **Yeni Oluşturulan Görsel:**\n\n{session['current_idea']}"
            )
        except Exception as e:
            logger.error(f"Görsel gönderilemedi: {e}")
            await query.message.reply_text(f"🎨 Yeni Görsel: {new_image_url}")
        
        # Mesajı güncelle
        content_preview = session['content'][:500] + "..." if len(session['content']) > 500 else session['content']
        
        keyboard = [
            [
                InlineKeyboardButton("🎨 Yeni Görsel", callback_data="new_image"),
                InlineKeyboardButton("📝 Yeni İçerik", callback_data="regenerate")
            ],
            [
                InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve"),
                InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            f"📝 **İçerik:**\n\n{content_preview}\n\n"
            f"Bu içerik uygun mu?",
            parse_mode='Markdown',
            reply_markup=reply_markup
        )
    
    def run(self):
        """Bot'u başlatır"""
        if not Config.TELEGRAM_BOT_TOKEN:
            logger.error("❌ Telegram bot token bulunamadı!")
            return
            
        application = Application.builder().token(Config.TELEGRAM_BOT_TOKEN).build()
        
        # Handlers
        application.add_handler(CommandHandler("start", self.start_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        application.add_handler(CallbackQueryHandler(self.handle_callback))
        
        logger.info("🤖 Basit Telegram Bot başlatılıyor...")
        logger.info(f"Bot: @dktZelos_bot")
        
        # Bot'u başlat
        application.run_polling()

if __name__ == "__main__":
    bot = SimpleTelegramBot()
    bot.run()
