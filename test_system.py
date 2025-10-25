#!/usr/bin/env python3
"""
Sistem test scripti
"""

import asyncio
import requests
import json
from ai_service import AIService
from instagram_service import InstagramService
from config import Config

class SystemTester:
    def __init__(self):
        self.ai_service = AIService()
        self.instagram_service = InstagramService()
        self.base_url = "http://localhost:8000"
    
    async def test_ai_service(self):
        """AI servisini test eder"""
        print("🤖 AI Servis Testi...")
        
        test_idea = "Çocuklarda dil gelişimi için ailelere öneriler"
        
        result = await self.ai_service.generate_post_content(test_idea)
        
        if result['success']:
            print("✅ AI servis çalışıyor")
            print(f"📝 Üretilen içerik: {result['content'][:100]}...")
            return True
        else:
            print(f"❌ AI servis hatası: {result['error']}")
            return False
    
    async def test_instagram_service(self):
        """Instagram servisini test eder"""
        print("📸 Instagram Servis Testi...")
        
        test_content = "Test post içeriği #test #dilgelişimi"
        
        result = await self.instagram_service.post_to_instagram(test_content)
        
        if result['success']:
            print("✅ Instagram servis çalışıyor")
            print(f"🔗 Post URL: {result.get('url', 'N/A')}")
            return True
        else:
            print(f"❌ Instagram servis hatası: {result['error']}")
            return False
    
    def test_mcp_server(self):
        """MCP server'ı test eder"""
        print("🔧 MCP Server Testi...")
        
        try:
            # Health check
            response = requests.get(f"{self.base_url}/health", timeout=5)
            if response.status_code == 200:
                print("✅ MCP server çalışıyor")
                return True
            else:
                print(f"❌ MCP server hatası: {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"❌ MCP server bağlantı hatası: {e}")
            return False
    
    def test_mcp_endpoints(self):
        """MCP endpoint'lerini test eder"""
        print("🔗 MCP Endpoint Testi...")
        
        # Generate post test
        try:
            payload = {
                "idea": "Test fikri",
                "user_context": "Dil konuşma terapisti"
            }
            response = requests.post(
                f"{self.base_url}/generate-post",
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                if result['success']:
                    print("✅ Generate post endpoint çalışıyor")
                    return True
                else:
                    print(f"❌ Generate post hatası: {result.get('error')}")
                    return False
            else:
                print(f"❌ Generate post HTTP hatası: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Generate post bağlantı hatası: {e}")
            return False
    
    def test_config(self):
        """Konfigürasyonu test eder"""
        print("⚙️ Konfigürasyon Testi...")
        
        required_vars = [
            'TELEGRAM_BOT_TOKEN',
            'OPENAI_API_KEY',
            'INSTAGRAM_ACCESS_TOKEN'
        ]
        
        missing_vars = []
        for var in required_vars:
            if not getattr(Config, var, None):
                missing_vars.append(var)
        
        if missing_vars:
            print(f"❌ Eksik konfigürasyon: {', '.join(missing_vars)}")
            return False
        else:
            print("✅ Konfigürasyon tamam")
            return True
    
    async def run_all_tests(self):
        """Tüm testleri çalıştırır"""
        print("🚀 Sistem Testi Başlatılıyor...")
        print("=" * 50)
        
        tests = [
            ("Konfigürasyon", self.test_config),
            ("MCP Server", self.test_mcp_server),
            ("MCP Endpoints", self.test_mcp_endpoints),
            ("AI Servis", self.test_ai_service),
            ("Instagram Servis", self.test_instagram_service)
        ]
        
        results = []
        
        for test_name, test_func in tests:
            print(f"\n📋 {test_name} Testi:")
            try:
                if asyncio.iscoroutinefunction(test_func):
                    result = await test_func()
                else:
                    result = test_func()
                results.append((test_name, result))
            except Exception as e:
                print(f"❌ {test_name} test hatası: {e}")
                results.append((test_name, False))
        
        # Sonuçları özetle
        print("\n" + "=" * 50)
        print("📊 Test Sonuçları:")
        
        passed = 0
        for test_name, result in results:
            status = "✅ BAŞARILI" if result else "❌ BAŞARISIZ"
            print(f"{test_name}: {status}")
            if result:
                passed += 1
        
        print(f"\n🎯 Toplam: {passed}/{len(results)} test başarılı")
        
        if passed == len(results):
            print("🎉 Tüm testler başarılı! Sistem hazır.")
        else:
            print("⚠️ Bazı testler başarısız. Lütfen konfigürasyonu kontrol edin.")
        
        return passed == len(results)

async def main():
    """Ana test fonksiyonu"""
    tester = SystemTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())
