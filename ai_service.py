import openai
import requests
import base64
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
        import random
        import time
        
        # Çeşitli ton ve stil seçenekleri
        tones = [
            "samimi ve sıcak",
            "profesyonel ve güvenilir", 
            "eğlenceli ve dinamik",
            "eğitici ve bilgilendirici",
            "motivasyonel ve ilham verici"
        ]
        
        styles = [
            "kısa ve öz",
            "detaylı ve açıklayıcı",
            "soru-cevap formatında",
            "liste halinde",
            "hikaye anlatımı"
        ]
        
        # Rastgele ton ve stil seç
        selected_tone = random.choice(tones)
        selected_style = random.choice(styles)
        
        # Zaman damgası ekle
        timestamp = int(time.time())
        
        system_prompt = f"""
        Sen bir dil konuşma terapisti için Instagram post içeriği üreten bir AI asistanısın.
        
        Kullanıcı profili: {user_context}
        Ton: {selected_tone}
        Stil: {selected_style}
        Zaman: {timestamp}
        
        ÖNEMLİ: Her seferinde farklı ve yaratıcı içerik üret. Tekrarlama!
        
        Görevlerin:
        1. Verilen fikri Instagram post formatına uygun hale getir
        2. Dil konuşma terapisi alanında uzman içerik üret
        3. {selected_tone} bir ton kullan
        4. {selected_style} bir yaklaşım benimse
        5. Hashtag'ler ekle (farklı olanlar)
        6. Emoji'ler kullan (aşırıya kaçmadan)
        7. Her seferinde farklı açılar ve perspektifler kullan
        
        Format:
        - Başlık (çekici ve farklı)
        - Ana içerik (2-3 paragraf, yaratıcı)
        - Hashtag'ler (çeşitli)
        - Call-to-action (farklı)
        """
        
        user_prompt = f"""
        Fikir: {idea}
        
        Bu fikri Instagram post formatında hazırla. Dil konuşma terapisi alanında uzman, 
        {selected_tone} ve {selected_style} bir içerik oluştur.
        
        ÖNEMLİ: 
        - Her seferinde farklı bir yaklaşım kullan
        - Yaratıcı ve özgün ol
        - Tekrarlama yapma
        - Zaman damgası: {timestamp}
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
    
    async def generate_image(self, content: str) -> Dict:
        """
        İçerik için dil terapisi temalı görsel üretir
        """
        import random
        import time
        
        # Çeşitli görsel prompt'ları
        visual_styles = [
            "modern minimalist therapy room",
            "colorful children's play area",
            "professional speech therapy session",
            "family-friendly therapy environment",
            "bright educational materials",
            "warm therapeutic setting",
            "interactive learning space",
            "child-friendly therapy tools"
        ]
        
        # Rastgele stil seç
        selected_style = random.choice(visual_styles)
        
        # Zaman damgası ekle (her seferinde farklı olması için)
        timestamp = int(time.time())
        
        # İçerikten anahtar kelimeleri çıkar
        keywords = self._extract_keywords(content)
        
        # İçerikten görsel prompt'u oluştur
        image_prompt = f"""
        {selected_style} with speech therapy theme,
        {keywords},
        professional photography,
        bright colors,
        warm lighting,
        Instagram square format,
        high quality,
        diverse representation,
        educational materials,
        therapy session,
        timestamp: {timestamp}
        """
        
        try:
            # Bing Image Creator API kullanımı
            headers = {
                'Ocp-Apim-Subscription-Key': Config.BING_API_KEY,
                'Content-Type': 'application/json'
            }
            
            # Bing Image Creator endpoint'i
            url = "https://api.bing.microsoft.com/v7.0/images/search"
            
            params = {
                'q': image_prompt,
                'count': 1,
                'offset': 0,
                'mkt': 'tr-TR',
                'safeSearch': 'Moderate',
                'imageType': 'Photo',
                'aspect': 'Square'
            }
            
            response = requests.get(url, headers=headers, params=params)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('value') and len(data['value']) > 0:
                    image_url = data['value'][0]['contentUrl']
                    
                    # Görseli indir ve base64'e çevir
                    img_response = requests.get(image_url)
                    if img_response.status_code == 200:
                        image_base64 = base64.b64encode(img_response.content).decode('utf-8')
                        
                        return {
                            "success": True,
                            "image_url": image_url,
                            "image_base64": image_base64,
                            "prompt": image_prompt
                        }
            
            return {
                "success": False,
                "error": "Görsel üretilemedi",
                "image_url": None
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "image_url": None
            }
    
    def _extract_keywords(self, content: str) -> str:
        """İçerikten anahtar kelimeleri çıkarır"""
        # Dil terapisi ile ilgili anahtar kelimeler
        therapy_keywords = [
            "çocuk", "dil", "konuşma", "terapi", "egzersiz", "gelişim",
            "aile", "öğrenme", "eğitim", "oyun", "aktivite", "materyal"
        ]
        
        # İçerikteki anahtar kelimeleri bul
        found_keywords = []
        content_lower = content.lower()
        
        for keyword in therapy_keywords:
            if keyword in content_lower:
                found_keywords.append(keyword)
        
        # En fazla 3 anahtar kelime döndür
        return ", ".join(found_keywords[:3]) if found_keywords else "speech therapy"
