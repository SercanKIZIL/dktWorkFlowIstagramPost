import requests
import json
from config import Config
from typing import Dict

class InstagramService:
    def __init__(self):
        self.access_token = Config.INSTAGRAM_ACCESS_TOKEN
        self.app_id = Config.INSTAGRAM_APP_ID
        self.app_secret = Config.INSTAGRAM_APP_SECRET
        self.base_url = "https://graph.facebook.com/v18.0"
    
    async def post_to_instagram(self, content: str, image_url: str = None) -> Dict:
        """
        Instagram'a post paylaşır
        """
        try:
            # 1. Media container oluştur (görsel varsa görsel postu, yoksa metin postu)
            if image_url:
                media_result = await self._create_media_container_with_image(content, image_url)
            else:
                media_result = await self._create_media_container(content)
            
            if not media_result['success']:
                return media_result
            
            # 2. Post'u yayınla
            publish_result = await self._publish_media(media_result['container_id'])
            
            if publish_result['success']:
                return {
                    'success': True,
                    'url': publish_result.get('url'),
                    'post_id': publish_result.get('post_id')
                }
            else:
                return publish_result
                
        except Exception as e:
            return {
                'success': False,
                'error': f"Instagram paylaşım hatası: {str(e)}"
            }
    
    async def _create_media_container(self, content: str) -> Dict:
        """
        Instagram media container oluşturur
        """
        url = f"{self.base_url}/{Config.INSTAGRAM_APP_ID}/media"
        
        data = {
            'access_token': self.access_token,
            'caption': content,
            'media_type': 'CAROUSEL'  # Metin postu için
        }
        
        try:
            response = requests.post(url, data=data)
            result = response.json()
            
            if 'id' in result:
                return {
                    'success': True,
                    'container_id': result['id']
                }
            else:
                return {
                    'success': False,
                    'error': f"Media container oluşturulamadı: {result}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': f"Media container hatası: {str(e)}"
            }
    
    async def _create_media_container_with_image(self, content: str, image_url: str) -> Dict:
        """
        Instagram media container oluşturur (görsel ile)
        """
        url = f"{self.base_url}/{Config.INSTAGRAM_APP_ID}/media"
        
        data = {
            'access_token': self.access_token,
            'image_url': image_url,
            'caption': content,
            'media_type': 'IMAGE'
        }
        
        try:
            response = requests.post(url, data=data)
            result = response.json()
            
            if response.status_code == 200 and 'id' in result:
                return {
                    'success': True,
                    'container_id': result['id']
                }
            else:
                return {
                    'success': False,
                    'error': f"Media container hatası: {result.get('error', 'Bilinmeyen hata')}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': f"Media container oluşturma hatası: {str(e)}"
            }
    
    async def _publish_media(self, container_id: str) -> Dict:
        """
        Media'yı yayınlar
        """
        url = f"{self.base_url}/{Config.INSTAGRAM_APP_ID}/media_publish"
        
        data = {
            'access_token': self.access_token,
            'creation_id': container_id
        }
        
        try:
            response = requests.post(url, data=data)
            result = response.json()
            
            if 'id' in result:
                return {
                    'success': True,
                    'post_id': result['id'],
                    'url': f"https://www.instagram.com/p/{result['id']}/"
                }
            else:
                return {
                    'success': False,
                    'error': f"Post yayınlanamadı: {result}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': f"Post yayınlama hatası: {str(e)}"
            }
    
    async def get_instagram_insights(self, post_id: str) -> Dict:
        """
        Post istatistiklerini alır
        """
        url = f"{self.base_url}/{post_id}/insights"
        
        params = {
            'access_token': self.access_token,
            'metric': 'impressions,reach,likes,comments,shares'
        }
        
        try:
            response = requests.get(url, params=params)
            result = response.json()
            
            return {
                'success': True,
                'insights': result.get('data', [])
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': f"İstatistik alma hatası: {str(e)}"
            }
