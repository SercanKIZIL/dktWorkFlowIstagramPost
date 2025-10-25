import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from ai_service import AIService
from instagram_service import InstagramService
from config import Config

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TelegramBot:
    def __init__(self):
        self.ai_service = AIService()
        self.instagram_service = InstagramService()
        self.user_sessions = {}  # Kullanıcı oturumları
        
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Bot başlatma komutu"""
        user_id = update.effective_user.id
        self.user_sessions[user_id] = {
            'state': 'waiting_for_idea',
            'current_idea': None,
            'generated_content': None
        }
        
        welcome_message = """
🎯 **Dil Konuşma Terapisti Instagram AI Asistanı**

Merhaba! Ben senin Instagram post içeriklerini üretmek için buradayım.

📝 **Nasıl çalışır:**
1. Bir fikir paylaş
2. AI içerik üretsin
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
        elif session['state'] == 'reviewing_content':
            await self.process_review(update, context, message_text)
    
    async def process_idea(self, update: Update, context: ContextTypes.DEFAULT_TYPE, idea: str):
        """Fikri işler ve AI içerik üretir"""
        user_id = update.effective_user.id
        session = self.user_sessions[user_id]
        
        # Loading mesajı
        loading_msg = await update.message.reply_text("🤖 AI içerik üretiyor... Lütfen bekleyin.")
        
        # AI içerik üretimi
        result = await self.ai_service.generate_post_content(idea)
        
        if result['success']:
            session['current_idea'] = idea
            session['generated_content'] = result['content']
            session['state'] = 'reviewing_content'
            
            # İçeriği göster
            content_preview = result['content'][:500] + "..." if len(result['content']) > 500 else result['content']
            
            keyboard = [
                [InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve")],
                [InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")],
                [InlineKeyboardButton("🔄 Yeniden Üret", callback_data="regenerate")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await loading_msg.edit_text(
                f"📝 **Üretilen İçerik:**\n\n{content_preview}\n\n"
                f"Bu içerik uygun mu?",
                parse_mode='Markdown',
                reply_markup=reply_markup
            )
        else:
            await loading_msg.edit_text(
                f"❌ Hata: {result['error']}\n\nLütfen tekrar deneyin."
            )
    
    async def process_review(self, update: Update, context: ContextTypes.DEFAULT_TYPE, review_text: str):
        """İçerik değerlendirmesini işler"""
        await update.message.reply_text(
            "Lütfen butonları kullanarak değerlendirme yapın.",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve"),
                InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")
            ]])
        )
    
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
    
    async def approve_content(self, query, session):
        """İçeriği onaylar ve Instagram'a paylaşır"""
        await query.answer("📤 Instagram'a paylaşılıyor...")
        
        # Instagram paylaşımı
        result = await self.instagram_service.post_to_instagram(
            session['generated_content']
        )
        
        if result['success']:
            await query.edit_message_text(
                "✅ **Başarılı!**\n\n"
                f"Post Instagram'da paylaşıldı!\n"
                f"URL: {result.get('url', 'N/A')}\n\n"
                "Yeni bir fikir paylaşmak için /start yazın.",
                parse_mode='Markdown'
            )
        else:
            await query.edit_message_text(
                f"❌ **Hata:**\n\n{result['error']}\n\n"
                "Lütfen tekrar deneyin.",
                parse_mode='Markdown'
            )
        
        # Oturumu temizle
        del self.user_sessions[query.from_user.id]
    
    async def reject_content(self, query, session):
        """İçeriği reddeder"""
        await query.edit_message_text(
            "❌ İçerik reddedildi.\n\n"
            "Yeni bir fikir paylaşmak için /start yazın."
        )
        
        # Oturumu temizle
        del self.user_sessions[query.from_user.id]
    
    async def regenerate_content(self, query, session):
        """İçeriği yeniden üretir"""
        await query.answer("🔄 Yeniden üretiliyor...")
        
        # Yeni içerik üret
        result = await self.ai_service.generate_post_content(session['current_idea'])
        
        if result['success']:
            session['generated_content'] = result['content']
            
            content_preview = result['content'][:500] + "..." if len(result['content']) > 500 else result['content']
            
            keyboard = [
                [InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve")],
                [InlineKeyboardButton("❌ Uygun Değil", callback_data="reject")],
                [InlineKeyboardButton("🔄 Yeniden Üret", callback_data="regenerate")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                f"📝 **Yeniden Üretilen İçerik:**\n\n{content_preview}\n\n"
                f"Bu içerik uygun mu?",
                parse_mode='Markdown',
                reply_markup=reply_markup
            )
        else:
            await query.edit_message_text(
                f"❌ Hata: {result['error']}\n\nLütfen tekrar deneyin."
            )
    
    def run(self):
        """Bot'u başlatır"""
        application = Application.builder().token(Config.TELEGRAM_BOT_TOKEN).build()
        
        # Handlers
        application.add_handler(CommandHandler("start", self.start_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        application.add_handler(CallbackQueryHandler(self.handle_callback))
        
        # Bot'u başlat
        application.run_polling()
