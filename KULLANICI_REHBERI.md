# Kullanıcı Rehberi - Başkası Nasıl Kullanır?

## 🎯 Proje Özeti
Bu proje, dil konuşma terapisti için Instagram post üretim otomasyonudur. Telegram bot üzerinden çalışır.

## 📋 Kurulum (İlk Kullanım)

### Gereksinimler
- Docker Desktop (macOS/Windows/Linux)
- İnternet bağlantısı

### Adımlar

#### 1. Groq API Key Al (Ücretsiz/Çok ucuz)
- https://console.groq.com/ adresine git
- Hesap oluştur (ücretsiz)
- API Key oluştur
- Key'i kopyala

#### 2. Hugging Face API Key Al (Görsel için - Opsiyonel)
- https://huggingface.co/settings/tokens adresine git
- Hesap oluştur (ücretsiz)
- Token oluştur
- Token'ı kopyala

#### 3. .env Dosyasını Düzenle
```env
# Telegram Bot (Zaten var)
TELEGRAM_BOT_TOKEN=8249642270:AAHZfE0-zQLicIlKMvaFsTYJZNJPgF9zTbo

# Groq API (Metin üretimi - Ücretsiz/Çok ucuz)
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
AI_PROVIDER=groq
AI_MODEL=llama-3.1-70b-versatile

# Hugging Face (Görsel üretimi - Ücretsiz)
HUGGINGFACE_API_KEY=hf_xxxxxxxxxxxxx
IMAGE_PROVIDER=huggingface

# Instagram (Zaten var)
INSTAGRAM_ACCESS_TOKEN=your_token
INSTAGRAM_APP_ID=your_id
INSTAGRAM_APP_SECRET=your_secret
```

#### 4. Sistemi Başlat
```bash
./baslat.sh
```

İlk başlatmada servisler otomatik kurulacak (2-5 dakika).

## 🚀 Kullanım

### Telegram Bot
1. Telegram'da bot'u bul: `@dktZelos_bot`
2. `/start` yaz
3. Bir fikir paylaş (örn: "çocuklarda dil gelişimi")
4. Bot içerik ve görsel üretecek
5. İçeriği beğenmediğin kısımları söyle
6. Onayladığında Instagram'a paylaşılacak

### n8n Workflow (Opsiyonel)
- http://localhost:5678 adresine git
- Admin/admin123 ile giriş yap
- Workflow'u import et

## 💰 Maliyet

### Ücretsiz Seçenekler:
- **Groq API**: Ücretsiz tier var (günde 14,400 istek)
- **Hugging Face**: Ücretsiz (günde 1000 istek)

### Çok Ucuz:
- **Groq API**: Aylık $5-10 yeterli (100K+ istek)

## 🔧 Sorun Giderme

### Bot yanıt vermiyor
```bash
docker logs instagram-ai-mcp
```

### Servisler çalışmıyor
```bash
docker ps
# Eğer boşsa:
./baslat.sh
```

### API key hatası
- `.env` dosyasında API key'lerin doğru olduğundan emin ol
- Groq ve Hugging Face key'lerini kontrol et

## 📊 Servisler

- **n8n**: http://localhost:5678
- **MCP Server**: http://localhost:8000
- **Telegram Bot**: @dktZelos_bot

## ✅ Avantajlar

1. **Ücretsiz/Çok Ucuz**: Groq + Hugging Face
2. **Herkes Kullanabilir**: Cloud servisler, local kurulum gerekmez
3. **Hızlı**: Groq çok hızlı yanıt veriyor
4. **Kolay**: Docker ile otomatik kurulum

## 🎯 Özet

**Sen Geliştirirken:**
- Local: Ollama + Stable Diffusion (ücretsiz)
- İnternet gerektirmez

**Başkası Kullanırken:**
- Cloud: Groq + Hugging Face (ücretsiz/çok ucuz)
- İnternet gerekir
- Kolay kurulum

Sadece `.env` dosyasında API key'lerini değiştir! 🚀
