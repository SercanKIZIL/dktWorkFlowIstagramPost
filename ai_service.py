import openai
from config import Config
from typing import Dict, List

class AIService:
    def __init__(self):
        openai.api_key = Config.OPENAI_API_KEY
        self.model = Config.AI_MODEL
        
    async def generate_post_content(self, idea: str, user_context: str = "") -> Dict:
        """
        Fikir üzerinden Instagram post içeriği üretir
        """
        system_prompt = f"""
        Sen bir dil konuşma terapisti için Instagram post içeriği üreten bir AI asistanısın.
        
        Kullanıcı profili: {user_context}
        
        Görevlerin:
        1. Verilen fikri Instagram post formatına uygun hale getir
        2. Dil konuşma terapisi alanında uzman içerik üret
        3. Etkileşimli ve eğitici bir ton kullan
        4. Hashtag'ler ekle
        5. Emoji'ler kullan (aşırıya kaçmadan)
        
        Format:
        - Başlık (çekici)
        - Ana içerik (2-3 paragraf)
        - Hashtag'ler
        - Call-to-action
        """
        
        user_prompt = f"""
        Fikir: {idea}
        
        Bu fikri Instagram post formatında hazırla. Dil konuşma terapisi alanında uzman, 
        eğitici ve etkileşimli bir içerik oluştur.
        """
        
        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE
            )
            
            content = response.choices[0].message.content
            
            return {
                "success": True,
                "content": content,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "content": None
            }
    
    async def review_content(self, content: str) -> Dict:
        """
        İçeriği gözden geçirir ve uygunluk değerlendirmesi yapar
        """
        review_prompt = f"""
        Bu Instagram post içeriğini değerlendir:
        
        {content}
        
        Değerlendirme kriterleri:
        1. Dil konuşma terapisi alanına uygunluk
        2. Profesyonel ton
        3. Eğitici değer
        4. Etkileşim potansiyeli
        5. Hashtag uygunluğu
        
        Puan: 1-10 arası
        Öneriler: İyileştirme önerileri
        Uygun mu: Evet/Hayır
        """
        
        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[
                    {"role": "user", "content": review_prompt}
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            review = response.choices[0].message.content
            
            return {
                "success": True,
                "review": review,
                "suitable": "Evet" in review
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "review": None
            }
