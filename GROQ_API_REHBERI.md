# Groq API Key Alma Rehberi

## 🚀 Hızlı Başlangıç

### 1. Groq Hesabı Oluştur
1. https://console.groq.com/ adresine git
2. "Sign Up" ile hesap oluştur (Google/Email ile)
3. Ücretsiz hesap açılır

### 2. API Key Oluştur
1. Sol menüden "API Keys" seç
2. "Create API Key" butonuna tıkla
3. Key adı ver (örn: "instagram-bot")
4. Key'i kopyala (bir daha göremezsin!)

### 3. .env Dosyasına Ekle
```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
```

### 4. Sistemi Başlat
```bash
./baslat.sh
```

## 💰 Maliyet

**Ücretsiz Tier:**
- Günde 14,400 istek
- Saniyede 30 istek
- Aylık ~400K istek

**Ücretli (Gerekirse):**
- Pay-as-you-go: $0.27/1M token
- Çok ucuz! 

## ⚡ Neden Groq?

- ✅ **Ücretsiz tier** (çok yeterli!)
- ✅ **Çok hızlı** (saniyede 30 istek!)
- ✅ **Güvenilir** (LLaMA modelleri)
- ✅ **Kolay** (OpenAI uyumlu API)

## 🎯 Kullanım

Key'i ekledikten sonra:
```bash
# Sistem başlat
./baslat.sh

# Telegram bot'a mesaj gönder
# @dktZelos_bot → /start
```

## ✅ Test

Bot çalışıyor mu kontrol et:
```bash
docker logs instagram-ai-mcp --tail 20
```

## 📞 Destek

Sorun olursa:
- Groq Console: https://console.groq.com/
- API Docs: https://console.groq.com/docs
