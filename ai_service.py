from openai import AsyncOpenAI
import requests
import base64
import json
from config import Config
from typing import Dict, List

class AIService:
    def __init__(self):
        self.provider = Config.AI_PROVIDER
        self.model = Config.AI_MODEL
        
        if self.provider == 'openai':
            self.client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)
        elif self.provider == 'xai':
            # xAI API (Grok - Ücretsiz/Çok ucuz)
            self.client = AsyncOpenAI(
                api_key=Config.XAI_API_KEY,
                base_url="https://api.x.ai/v1"
            )
        elif self.provider == 'groq':
            # Groq API (Çok ucuz/ücretsiz, çok hızlı)
            self.client = AsyncOpenAI(
                api_key=Config.GROQ_API_KEY,
                base_url="https://api.groq.com/openai/v1"
            )
        elif self.provider == 'ollama':
            self.ollama_url = Config.OLLAMA_BASE_URL
            # Ollama için OpenAI uyumlu client (Ollama OpenAI API'sini destekler)
            self.client = AsyncOpenAI(
                base_url=f"{self.ollama_url}/v1",
                api_key="ollama"  # Ollama API key gerektirmez
            )
        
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
        
        📱 MARKA: Konuşan Adımlar (DKT)
        
        Kullanıcı profili: {user_context}
        Ton: {selected_tone}
        Stil: {selected_style}
        Zaman: {timestamp}
        
        KRİTİK KURALLAR (MUTLAKA UYULMALI):
        1. SADECE TÜRKÇE KULLAN - Hiçbir yabancı kelime, ifade veya cümle kullanma
        2. YAZIM KURALLARINA DİKKAT ET - Türkçe yazım kurallarına %100 uy
        3. METNİN TAMAMI TÜRKÇE OLMALI - İngilizce, İspanyolca, Vietnamca veya başka hiçbir dil kullanma
        4. Türkçe karakterleri doğru kullan (ı, ş, ğ, ü, ö, ç)
        5. Hiçbir dil karışıklığı yapma
        
        ÖNEMLİ: Her seferinde farklı ve yaratıcı içerik üret. Tekrarlama!
        
        INSTAGRAM POST FORMATI (ZORUNLU):
        - Başlık: Çekici, farklı, kısa (3-8 kelime)
        - Ana İçerik: 3-5 paragraf, her paragraf 2-4 cümle
        - Call-to-Action: Etkili ve net ("Konuşan Adımlar ile iletişime geçin!" gibi)
        - Hashtag'ler: 8-12 adet, SADECE TÜRKÇE, çeşitli
        - Emoji'ler: Uygun yerlerinde (aşırıya kaçmadan)
        
        Görevlerin:
        1. Verilen fikri Instagram post formatına uygun hale getir
        2. Dil konuşma terapisi alanında uzman içerik üret
        3. {selected_tone} bir ton kullan
        4. {selected_style} bir yaklaşım benimse
        5. "Konuşan Adımlar (DKT)" markasını yansıtır (profesyonel, güvenilir, samimi)
        6. Hashtag'ler ekle (farklı olanlar, SADECE TÜRKÇE)
        7. Emoji'ler kullan (aşırıya kaçmadan)
        8. Her seferinde farklı açılar ve perspektifler kullan
        9. TÜM METİN SADECE TÜRKÇE OLMALI
        10. Her satırın mantıklı ve bağlantılı olması
        
        Format:
        - Başlık (çekici ve farklı, TÜRKÇE)
        - Ana içerik (3-5 paragraf, yaratıcı, SADECE TÜRKÇE)
        - Hashtag'ler (çeşitli, 8-12, TÜRKÇE)
        - Call-to-action (Konuşan Adımlar markalı, TÜRKÇE)
        """
        
        user_prompt = f"""
        Fikir: {idea}
        
        Bu fikri Instagram post formatında hazırla. Dil konuşma terapisi alanında uzman, 
        {selected_tone} ve {selected_style} bir içerik oluştur.
        
        MARKALAMA: Tüm içerikte "Konuşan Adımlar (DKT)" ruhunu yansıt: profesyonel, güvenilir, samimi ve eğitici.
        
        KRİTİK KURALLAR:
        - SADECE TÜRKÇE KULLAN - Hiçbir yabancı kelime kullanma
        - YAZIM KURALLARINA DİKKAT ET - Türkçe yazım kurallarına %100 uy
        - METNİN TAMAMI TÜRKÇE OLMALI - İngilizce, İspanyolca, Vietnamca veya başka hiçbir dil kullanma
        - Hiçbir dil karışıklığı yapma
        - Türkçe karakterleri doğru kullan
        
        INSTAGRAM FORMAT (MUTLAKA):
        • Başlık (3-8 kelime, çekici ve farklı)
        • 3-5 paragraf (her paragraf 2-4 cümle)
        • Call-to-Action (Konuşan Adımlar referanslı)
        • 8-12 Türkçe hashtag
        
        ÖNEMLİ: 
        - Her seferinde farklı bir yaklaşım kullan
        - Yaratıcı ve özgün ol
        - Tekrarlama yapma
        - Zaman damgası: {timestamp}
        - SADECE TÜRKÇE YAZ
        - Konuşan Adımlar markalı, profesyonel bir ton koru
        """
        
        try:
            response = await self.client.chat.completions.create(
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
            response = await self.client.chat.completions.create(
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
            # Görsel provider'a göre görsel üret
            image_provider = Config.IMAGE_PROVIDER
            
            # Görsel üretimini atla
            if image_provider == 'skip' or image_provider == 'none':
                # Görsel üretimini atla
                return {
                    "success": False,
                    "error": "Görsel üretimi şu an devre dışı",
                    "image_url": None
                }
            elif image_provider == 'pexels':
                # Pexels API (Ücretsiz)
                return await self._generate_image_pexels(image_prompt)
            elif image_provider == 'huggingface':
                # Hugging Face Inference API (Ücretsiz)
                return await self._generate_image_huggingface(image_prompt)
            elif image_provider == 'bing':
                # Bing Image Creator
                return await self._generate_image_bing(image_prompt)
            elif image_provider == 'local':
                # Local Stable Diffusion (Ücretsiz ve Limitsiz)
                return await self._generate_image_local(image_prompt)
            else:
                # Varsayılan: atla
                return {
                    "success": False,
                    "error": "Görsel üretimi yapılandırılmamış",
                    "image_url": None
                }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "image_url": None
            }
    
    async def _generate_image_huggingface(self, prompt: str) -> Dict:
        """Hugging Face ile görsel üretir (Ücretsiz)"""
        try:
            # Hugging Face Inference API endpoint
            url = f"https://api-inference.huggingface.co/models/{Config.HUGGINGFACE_IMAGE_MODEL}"
            
            headers = {}
            if Config.HUGGINGFACE_API_KEY:
                headers["Authorization"] = f"Bearer {Config.HUGGINGFACE_API_KEY}"
            
            payload = {
                "inputs": prompt[:200],  # Prompt'u kısalt (max 200 karakter)
                "parameters": {
                    "width": 512,
                    "height": 512,
                    "num_inference_steps": 20
                }
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                # Görsel başarıyla üretildi
                image_base64 = base64.b64encode(response.content).decode('utf-8')
                return {
                    "success": True,
                    "image_base64": image_base64,
                    "prompt": prompt
                }
            elif response.status_code == 503:
                # Model yükleniyor, beklememiz gerekiyor
                return {
                    "success": False,
                    "error": "Model yükleniyor, lütfen birkaç saniye sonra tekrar deneyin",
                    "image_url": None
                }
            else:
                error_msg = response.text[:200] if response.text else f"HTTP {response.status_code}"
                return {
                    "success": False,
                    "error": f"Hugging Face hatası: {error_msg}",
                    "image_url": None
                }
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Görsel üretimi zaman aşımına uğradı",
                "image_url": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Görsel üretim hatası: {str(e)}",
                "image_url": None
            }
    
    async def _generate_image_bing(self, prompt: str) -> Dict:
        """Bing Image Creator ile görsel üretir"""
        headers = {
            'Ocp-Apim-Subscription-Key': Config.BING_API_KEY,
            'Content-Type': 'application/json'
        }
        
        url = "https://api.bing.microsoft.com/v7.0/images/search"
        
        params = {
            'q': prompt,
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
                
                img_response = requests.get(image_url)
                if img_response.status_code == 200:
                    image_base64 = base64.b64encode(img_response.content).decode('utf-8')
                    
                    return {
                        "success": True,
                        "image_url": image_url,
                        "image_base64": image_base64,
                        "prompt": prompt
                    }
        
        return {
            "success": False,
            "error": "Görsel üretilemedi",
            "image_url": None
        }
    
    async def _generate_image_local(self, prompt: str) -> Dict:
        """Local Stable Diffusion ile görsel üretir"""
        try:
            # Local Stable Diffusion endpoint
            url = f"{Config.STABLE_DIFFUSION_URL}/api/txt2img"
            headers = {"Content-Type": "application/json"}
            
            payload = {
                "prompt": prompt,
                "negative_prompt": "ugly, blurry, low quality, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
                "steps": 20,
                "cfg_scale": 7,
                "width": 512,
                "height": 512,
                "sampler_name": "DPM++ 2M Karras"
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            
            if response.status_code == 200:
                image_data = response.json()
                if image_data.get('images') and len(image_data['images']) > 0:
                    # Base64 encoded image
                    image_base64 = image_data['images'][0]
                    
                    return {
                        "success": True,
                        "image_base64": image_base64,
                        "prompt": prompt
                    }
                else:
                    return {
                        "success": False,
                        "error": "Görsel üretilemedi veya yanıt formatı yanlış",
                        "image_url": None
                    }
            elif response.status_code == 429:
                return {
                    "success": False,
                    "error": "Çok fazla istek, lütfen biraz bekleyin",
                    "image_url": None
                }
            else:
                error_msg = response.text[:200] if response.text else f"HTTP {response.status_code}"
                return {
                    "success": False,
                    "error": f"Local Stable Diffusion hatası: {error_msg}",
                    "image_url": None
                }
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Görsel üretimi zaman aşımına uğradı",
                "image_url": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Görsel üretim hatası: {str(e)}",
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

    async def _generate_image_pexels(self, prompt: str) -> Dict:
        """Pexels API ile görsel arar ve döndürür"""
        try:
            # Pexels API endpoint
            url = "https://api.pexels.com/v1/search"
            
            headers = {
                "Authorization": Config.PEXELS_API_KEY
            }
            
            # Çocuk-friendly, animasyon/çizgi roman tarzı görseller ara
            keywords = "children illustration animation cartoon therapy"
            
            # Rastgele sayfa seç (her seferde farklı görsel)
            import random
            random_page = random.randint(1, 10)
            
            params = {
                "query": keywords,
                "per_page": 1,
                "page": random_page,
                "orientation": "landscape"
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('photos') and len(data['photos']) > 0:
                    photo = data['photos'][0]
                    image_url = photo['src']['large']
                    photographer = photo.get('photographer', 'Pexels')
                    
                    # Fotoğrafı base64'e dönüştür
                    img_response = requests.get(image_url, timeout=10)
                    if img_response.status_code == 200:
                        image_base64 = base64.b64encode(img_response.content).decode('utf-8')
                        
                        return {
                            "success": True,
                            "image_url": image_url,
                            "image_base64": image_base64,
                            "prompt": prompt,
                            "credit": photographer
                        }
            
            return {
                "success": False,
                "error": "Pexels'de uygun fotoğraf bulunamadı",
                "image_url": None
            }
            
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "error": "Pexels API zaman aşımına uğradı",
                "image_url": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Pexels API hatası: {str(e)}",
                "image_url": None
            }
