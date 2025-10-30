import asyncio
import logging
import json
from datetime import datetime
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
        self.conversation_history = {}  # Konuşma geçmişi
        self.load_conversation_history()
    
    def load_conversation_history(self):
        """Konuşma geçmişini yükler"""
        try:
            with open('conversation_history.json', 'r', encoding='utf-8') as f:
                self.conversation_history = json.load(f)
        except FileNotFoundError:
            self.conversation_history = {}
    
    def save_conversation_history(self):
        """Konuşma geçmişini kaydeder"""
        try:
            with open('conversation_history.json', 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Konuşma geçmişi kaydedilemedi: {e}")
    
    def add_to_conversation_history(self, user_id: int, role: str, content: str):
        """Konuşma geçmişine ekler"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat()
        })
        
        # Son 10 mesajı tut
        if len(self.conversation_history[user_id]) > 10:
            self.conversation_history[user_id] = self.conversation_history[user_id][-10:]
        
        self.save_conversation_history()
    
    def get_conversation_history(self, user_id: int, limit: int = 5) -> str:
        """Kullanıcının konuşma geçmişini döndürür (geri bildirimleri dahil)"""
        if user_id not in self.conversation_history:
            return ""
        
        history = ""
        recent_messages = self.conversation_history[user_id][-limit:]
        
        for msg in recent_messages:
            role = msg['role']
            content = msg['content'][:200] if len(msg['content']) > 200 else msg['content']
            history += f"{role}: {content}\n"
        
        return history
        
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Bot başlatma komutu"""
        user_id = update.effective_user.id
        self.user_sessions[user_id] = {
            'state': 'waiting_for_idea',
            'current_idea': None,
            'generated_content': None,
            'generated_image': None,
            'feedback_count': 0
        }
        
        welcome_message = """
🎯 **Dil Konuşma Terapisti Instagram AI Asistanı**

Merhaba! Ben senin Instagram post içeriklerini üretmek için buradayım.

📝 **Nasıl çalışır:**
• Sadece bir fikir yaz, ben içerik üreteyim
• Beğenmediğin kısımları söyle, düzelteyim
• Hafızamda son konuşmalarımızı tutuyorum
• Her seferinde farklı görseller üretiyorum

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
            await self.process_feedback(update, context, message_text)
        elif session['state'] == 'waiting_for_feedback':
            await self.process_feedback(update, context, message_text)
    
    async def process_idea(self, update: Update, context: ContextTypes.DEFAULT_TYPE, idea: str):
        """Fikri işler ve AI içerik üretir"""
        user_id = update.effective_user.id
        session = self.user_sessions[user_id]
        
        # Konuşma geçmişine ekle
        self.add_to_conversation_history(user_id, "user", idea)
        
        # Loading mesajı
        loading_msg = await update.message.reply_text("🤖 AI içerik ve görsel üretiyor... Lütfen bekleyin.")
        
        # Konuşma geçmişini al
        conversation_context = self.get_conversation_history(user_id, limit=3)
        
        # AI içerik üretimi (konuşma geçmişi ile)
        enhanced_idea = f"{idea}\n\n{conversation_context}"
        result = await self.ai_service.generate_post_content(enhanced_idea, "Dil konuşma terapisti")
        
        if result['success']:
            session['current_idea'] = idea
            session['generated_content'] = result['content']
            
            # Görsel üretimi
            try:
                image_result = await self.ai_service.generate_image(result['content'])
                if image_result['success']:
                    session['generated_image'] = image_result.get('image_url') or image_result.get('image_base64')
                    logger.info(f"✅ Görsel üretildi: {image_result.get('image_url', 'base64')[:50]}")
                else:
                    logger.warning(f"⚠️ Görsel üretilemedi: {image_result.get('error', 'Bilinmeyen hata')}")
                    session['generated_image'] = None
            except Exception as e:
                logger.error(f"❌ Görsel üretim hatası: {e}")
                session['generated_image'] = None
            
            session['state'] = 'reviewing_content'
            
            # İçeriği göster (tam içerik)
            full_content = result['content']
            
            keyboard = [
                [InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve")],
                [InlineKeyboardButton("✏️ Düzenle", callback_data="edit")],
                [InlineKeyboardButton("🔄 Yeniden Üret", callback_data="regenerate")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            message_text = f"📝 **Üretilen İçerik:**\n\n{full_content}\n\n"
            
            # Görsel durumu
            if session.get('generated_image'):
                message_text += "🖼️ **Görsel de üretildi!**\n\n"
            else:
                message_text += "⚠️ Görsel üretilemedi (metin postu olarak paylaşılacak)\n\n"
            
            message_text += "Bu içerik uygun mu? Beğenmediğin kısımları söyleyebilirsin."
            
            await loading_msg.edit_text(
                message_text,
                parse_mode='Markdown',
                reply_markup=reply_markup
            )
        else:
            await loading_msg.edit_text(
                f"❌ Hata: {result['error']}\n\nLütfen tekrar deneyin."
            )
    
    async def process_feedback(self, update: Update, context: ContextTypes.DEFAULT_TYPE, feedback_text: str):
        """Geri bildirimi işler ve içeriği düzenler"""
        user_id = update.effective_user.id
        session = self.user_sessions[user_id]
        
        # Konuşma geçmişine ekle
        self.add_to_conversation_history(user_id, "user", f"Geri bildirim: {feedback_text}")
        
        # Loading mesajı
        loading_msg = await update.message.reply_text("✏️ Geri bildiriminizi işliyorum...")
        
        # Konuşma geçmişini al (önceki geri bildirimleri dahil)
        conversation_context = self.get_conversation_history(user_id, limit=5)
        
        # AI ile içeriği düzenle
        edit_prompt = f"""
        DÜZENLEME GÖREVİ - KRİTİK!
        
        ORİJİNAL İÇERİK (Başlangıç):
        {session.get('original_content', session['generated_content'])}
        
        MEVCUT İÇERİK (Son hali):
        {session['generated_content']}
        
        ÖNCEKİ GERİ BİLDİRİMLER (Konuşma geçmişi):
        {conversation_context}
        
        YENİ GERİ BİLDİRİM:
        {feedback_text}
        
        MUTLAKA UYULMASI GEREKEN KURALLAR:
        1. Kullanıcının SON geri bildirimini KELİME KELİME ve TAM OLARAK uygula
        2. Önceki tüm geri bildirimleri de hatırla ve uygula
        3. Eğer "{feedback_text}" diyorsa, BUNU MUTLAKA YAP
        4. İçeriği TAM ve EKSİKSİZ düzenle - yarım bırakma
        5. Bağlamı koru - önceki geri bildirimleri unutma
        6. SADECE TÜRKÇE kullan
        
        ÖRNEKLER:
        - "2. paragraf olmasın" → 2. paragrafı TAMAMEN SİL
        - "Kısalt" → İçeriği GERÇEKTEN KISALT (önceki versiyondan daha kısa)
        - "Başlık değişsin" → Başlığı TAMAMEN DEĞİŞTİR
        
        ŞİMDİ NE YAPMALISIN:
        Kullanıcı "{feedback_text}" istiyor.
        Bu istediği şeyi TAM OLARAK, KELİME KELİME yap!
        Önceki geri bildirimleri de unutma!
        İçeriği TAM ve EKSİKSİZ hazırla!
        """
        
        # Orijinal içeriği sakla (ilk kez düzenleniyorsa)
        if 'original_content' not in session:
            session['original_content'] = session['generated_content']
        
        result = await self.ai_service.generate_post_content(edit_prompt, "Dil konuşma terapisti")
        
        if result['success']:
            session['generated_content'] = result['content']
            session['feedback_count'] += 1
            
            # Konuşma geçmişine ekle
            self.add_to_conversation_history(user_id, "assistant", f"Düzenlenmiş içerik: {result['content'][:200]}...")
            
            # Tam içeriği göster
            full_content = result['content']
            
            keyboard = [
                [InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve")],
                [InlineKeyboardButton("✏️ Daha Fazla Düzenle", callback_data="edit")],
                [InlineKeyboardButton("🔄 Yeniden Üret", callback_data="regenerate")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await loading_msg.edit_text(
                f"✏️ **Düzenlenmiş İçerik:**\n\n{full_content}\n\n"
                f"Bu şekilde nasıl? Başka bir değişiklik istersen söyle!",
                parse_mode='Markdown',
                reply_markup=reply_markup
            )
        else:
            await loading_msg.edit_text(
                f"❌ Düzenleme hatası: {result['error']}\n\nLütfen tekrar deneyin."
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
        elif query.data == "edit":
            await self.request_feedback(query, session)
        elif query.data == "regenerate":
            await self.regenerate_content(query, session)
    
    async def approve_content(self, query, session):
        """İçeriği onaylar ve Instagram'a paylaşır"""
        await query.answer("📤 Instagram'a paylaşılıyor...")
        
        # Instagram paylaşımı (görsel ile)
        result = await self.instagram_service.post_to_instagram(
            session['generated_content'],
            session.get('generated_image')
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
    
    async def request_feedback(self, query, session):
        """Geri bildirim ister"""
        await query.edit_message_text(
            "✏️ **İçeriği düzenlemek istiyorsun!**\n\n"
            "Beğenmediğin kısımları söyle, nasıl değiştirmemi istediğini belirt.\n\n"
            "Örnek:\n"
            "• 'Başlığı daha çekici yap'\n"
            "• 'Daha kısa olsun'\n"
            "• 'Hashtag'leri değiştir'\n"
            "• 'Tonunu daha samimi yap'",
            parse_mode='Markdown'
        )
        
        session['state'] = 'waiting_for_feedback'
    
    async def regenerate_content(self, query, session):
        """İçeriği yeniden üretir"""
        await query.answer("🔄 Yeniden üretiliyor...")
        
        # Konuşma geçmişini al
        conversation_context = self.get_conversation_history(query.from_user.id, limit=3)
        
        # Yeni içerik üret (konuşma geçmişi ile)
        enhanced_idea = f"{session['current_idea']}\n\n{conversation_context}"
        result = await self.ai_service.generate_post_content(enhanced_idea, "Dil konuşma terapisti")
        
        if result['success']:
            session['generated_content'] = result['content']
            
            # Yeni görsel üret
            try:
                image_result = await self.ai_service.generate_image(result['content'])
                if image_result['success']:
                    session['generated_image'] = image_result.get('image_url') or image_result.get('image_base64')
                    logger.info(f"✅ Yeni görsel üretildi")
                else:
                    logger.warning(f"⚠️ Görsel üretilemedi: {image_result.get('error', 'Bilinmeyen hata')}")
                    session['generated_image'] = None
            except Exception as e:
                logger.error(f"❌ Görsel üretim hatası: {e}")
                session['generated_image'] = None
            
            # Tam içeriği göster
            full_content = result['content']
            
            keyboard = [
                [InlineKeyboardButton("✅ Uygun - Paylaş", callback_data="approve")],
                [InlineKeyboardButton("✏️ Düzenle", callback_data="edit")],
                [InlineKeyboardButton("🔄 Yeniden Üret", callback_data="regenerate")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            message_text = f"📝 **Yeniden Üretilen İçerik:**\n\n{full_content}\n\n"
            
            # Görsel durumu
            if session.get('generated_image'):
                message_text += "🖼️ **Yeni görsel de üretildi!**\n\n"
            else:
                message_text += "⚠️ Görsel üretilemedi (metin postu olarak paylaşılacak)\n\n"
            
            message_text += "Bu içerik uygun mu? Beğenmediğin kısımları söyleyebilirsin."
            
            await query.edit_message_text(
                message_text,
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
