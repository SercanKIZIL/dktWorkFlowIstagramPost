import asyncio
import logging
import os
from typing import Dict
from datetime import datetime
import requests
from io import BytesIO
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import cv2
import numpy as np
import subprocess
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VideoGenerator:
    """Instagram Reels (15 sn video) oluşturucu"""
    
    def __init__(self):
        self.output_dir = "/tmp/video_output"
        os.makedirs(self.output_dir, exist_ok=True)
    
    async def generate_video(self, content: str, image_urls: list = None) -> Dict:
        """Metin ve görselden 15 sn video oluştur"""
        try:
            # 1. Görselleri hazırla
            if not image_urls or len(image_urls) < 3:
                logger.info("🖼️ Eksik görsel, Pexels'den çekiliyor...")
                image_urls = await self._fetch_images_from_pexels(3)
            
            if not image_urls:
                return {"success": False, "error": "Görsel çekilemedi", "video_path": None}
            
            # 2. Seslendirme oluştur
            logger.info("🎤 Seslendirme oluşturuluyor...")
            audio_path = await self._generate_audio(content)
            if not audio_path:
                return {"success": False, "error": "Seslendirme oluşturulamadı", "video_path": None}
            
            # 3. Video oluştur
            logger.info("🎬 Video oluşturuluyor...")
            video_path = await self._create_video(image_urls, audio_path, content)
            
            if video_path:
                logger.info(f"✅ Video oluşturuldu: {video_path}")
                return {"success": True, "video_path": video_path, "error": None}
            else:
                return {"success": False, "error": "Video oluşturulamadı", "video_path": None}
        
        except Exception as e:
            logger.error(f"❌ Video oluşturma hatası: {e}")
            return {"success": False, "error": str(e), "video_path": None}
    
    async def _fetch_images_from_pexels(self, count: int = 3) -> list:
        """Pexels'den rastgele görseller çek"""
        try:
            import random
            urls = []
            for _ in range(count):
                page = random.randint(1, 10)
                params = {
                    "query": "children illustration animation cartoon therapy",
                    "per_page": 1,
                    "page": page,
                    "orientation": "landscape"
                }
                headers = {"Authorization": Config.PEXELS_API_KEY}
                response = requests.get("https://api.pexels.com/v1/search", headers=headers, params=params, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get('photos'):
                        url = data['photos'][0]['src']['large']
                        urls.append(url)
            
            return urls[:count]
        except Exception as e:
            logger.error(f"Pexels'den görsel çekme hatası: {e}")
            return []
    
    async def _generate_audio(self, text: str) -> str:
        """gTTS ile sesli anlatım oluştur"""
        try:
            sentences = text.split('.')[:3]
            audio_text = '. '.join([s.strip() for s in sentences if s.strip()])
            
            if len(audio_text) > 500:
                audio_text = audio_text[:500] + "..."
            
            audio_path = os.path.join(self.output_dir, f"audio_{datetime.now().timestamp()}.mp3")
            
            tts = gTTS(text=audio_text, lang='tr', slow=False)
            tts.save(audio_path)
            
            logger.info(f"✅ Ses dosyası oluşturuldu: {audio_path}")
            return audio_path
        
        except Exception as e:
            logger.error(f"Seslendirme hatası: {e}")
            return None
    
    async def _create_video(self, image_urls: list, audio_path: str, content: str) -> str:
        """PIL + OpenCV ile video oluştur"""
        try:
            frames = []
            frame_duration = 5
            fps = 24
            frames_per_image = frame_duration * fps
            
            for i, url in enumerate(image_urls[:3]):
                logger.info(f"🖼️ Görsel {i+1} işleniyor...")
                try:
                    img_response = requests.get(url, timeout=10)
                    img = Image.open(BytesIO(img_response.content))
                    img = img.resize((1920, 1080), Image.Resampling.LANCZOS)
                    
                    # Watermark ekle
                    draw = ImageDraw.Draw(img)
                    text = "👣 Konuşan Adımlar (DKT)"
                    try:
                        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
                    except:
                        font = ImageFont.load_default()
                    
                    bbox = draw.textbbox((0, 0), text, font=font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]
                    x = (1920 - text_width) // 2
                    y = 1000
                    
                    draw.text((x, y), text, fill=(255, 255, 255), font=font)
                    
                    # numpy array'e çevir
                    img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
                    
                    # Frame'leri ekle
                    for _ in range(frames_per_image):
                        frames.append(img_cv)
                
                except Exception as e:
                    logger.warning(f"Görsel {i+1} işlenme hatası: {e}")
            
            if not frames:
                return None
            
            # Video dosyası oluştur (ffmpeg ile)
            output_path = os.path.join(self.output_dir, f"final_{datetime.now().timestamp()}.mp4")
            
            # Frame'leri PNG olarak kaydet
            frame_dir = os.path.join(self.output_dir, f"frames_{datetime.now().timestamp()}")
            os.makedirs(frame_dir, exist_ok=True)
            
            for idx, frame in enumerate(frames):
                frame_path = os.path.join(frame_dir, f"frame_{idx:05d}.png")
                cv2.imwrite(frame_path, frame)
            
            # FFmpeg ile video oluştur
            try:
                cmd = [
                    'ffmpeg', '-framerate', str(fps), '-i', os.path.join(frame_dir, 'frame_%05d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', output_path, '-y'
                ]
                subprocess.run(cmd, capture_output=True, timeout=120)
                logger.info(f"✅ Video oluşturuldu (görüntü)")
            except Exception as e:
                logger.error(f"FFmpeg video oluşturma hatası: {e}")
                return None
            logger.info(f"✅ Video frames yazıldı")
            
            # Ses ekle (ffmpeg)
            if audio_path and os.path.exists(audio_path):
                try:
                    final_output = output_path.replace('.mp4', '_final.mp4')
                    cmd = [
                        'ffmpeg', '-i', output_path, '-i', audio_path,
                        '-c:v', 'copy', '-c:a', 'aac', '-map', '0:v:0', '-map', '1:a:0',
                        '-shortest', final_output, '-y'
                    ]
                    subprocess.run(cmd, capture_output=True, timeout=60)
                    os.replace(final_output, output_path)
                    logger.info(f"✅ Ses eklendi")
                except Exception as e:
                    logger.warning(f"Ses ekleme hatası: {e}")
            
            logger.info(f"✅ Video başarıyla oluşturuldu: {output_path}")
            return output_path
        
        except Exception as e:
            logger.error(f"Video oluşturma hatası: {e}")
            return None

async def generate_instagram_reel(content: str, image_urls: list = None) -> Dict:
    """Async wrapper"""
    generator = VideoGenerator()
    return await generator.generate_video(content, image_urls)
