# Instagram AI Post Otomasyonu - Kullanım Kılavuzu

## 🎯 Sistem Özeti

Bu sistem, dil konuşma terapisti için AI destekli Instagram post üretim otomasyonudur. Telegram bot üzerinden fikir girişi yapılır, AI içerik üretir, onay sistemi ile kontrol edilir ve Instagram'a otomatik paylaşılır.

## 🏗️ Sistem Mimarisi

```
Telegram Bot ↔ MCP Server ↔ AI Service ↔ Instagram API
     ↓              ↓
   n8n Workflow ← Webhook
```

## 📋 Kurulum Adımları

### 1. Gerekli API'lar

#### Telegram Bot
1. [@BotFather](https://t.me/BotFather) ile konuş
2. `/newbot` komutu ile yeni bot oluştur
3. Bot token'ını al
4. `.env` dosyasına `TELEGRAM_BOT_TOKEN` olarak ekle

#### OpenAI API
1. [OpenAI Platform](https://platform.openai.com/) hesap oluştur
2. API key oluştur
3. `.env` dosyasına `OPENAI_API_KEY` olarak ekle

#### Instagram API
1. [Facebook Developers](https://developers.facebook.com/) hesap oluştur
2. Instagram Basic Display uygulaması oluştur
3. Access token al
4. `.env` dosyasına Instagram bilgilerini ekle

### 2. Sistem Başlatma

```bash
# Tüm servisleri başlat
./start.sh

# Veya manuel olarak
python3 main.py
```

## 🤖 Kullanım

### Telegram Bot Komutları

- `/start` - Bot'u başlat
- Fikir paylaş - AI içerik üretir
- Butonlar ile onay/red

### n8n Workflow

1. http://localhost:5678 adresine git
2. Admin/admin123 ile giriş yap
3. `n8n_workflow.json` dosyasını import et
4. Workflow'u aktif et

## 🔧 MCP Server Endpoints

### POST /generate-post
```json
{
  "idea": "Çocuklarda dil gelişimi",
  "user_context": "Dil konuşma terapisti"
}
```

### POST /review-content
```json
{
  "content": "Post içeriği...",
  "criteria": ["profesyonel", "eğitici"]
}
```

### POST /post-to-instagram
```json
{
  "content": "Post içeriği...",
  "hashtags": ["#dilgelişimi", "#terapi"]
}
```

## 📊 Sistem Akışı

1. **Fikir Girişi**: Telegram'dan fikir paylaşılır
2. **AI Üretim**: OpenAI ile içerik üretilir
3. **İnceleme**: AI içeriği gözden geçirir
4. **Onay**: Kullanıcı onaylar/reddeder
5. **Paylaşım**: Instagram'a otomatik paylaşılır

## 🛠️ Geliştirme

### Yeni Özellik Ekleme

1. `ai_service.py` - AI özellikleri
2. `telegram_bot.py` - Bot komutları
3. `instagram_service.py` - Instagram entegrasyonu
4. `mcp_server.py` - API endpoints

### Test

```bash
# MCP Server test
curl -X POST http://localhost:8000/generate-post \
  -H "Content-Type: application/json" \
  -d '{"idea": "Test fikri"}'

# Health check
curl http://localhost:8000/health
```

## 🔒 Güvenlik

- API key'leri `.env` dosyasında sakla
- Production'da HTTPS kullan
- Rate limiting ekle
- Input validation yap

## 📈 Monitoring

- Log dosyaları: `logs/`
- n8n execution history
- Instagram analytics
- Telegram bot logs

## 🚨 Sorun Giderme

### Bot çalışmıyor
- Token kontrolü
- Python bağımlılıkları
- Port çakışması

### AI üretmiyor
- OpenAI API key
- Rate limit
- Model erişimi

### Instagram paylaşmıyor
- Access token
- App permissions
- API limits

## 📞 Destek

- GitHub Issues
- Telegram: @your_username
- Email: your@email.com

## 🔄 Güncellemeler

```bash
git pull origin main
pip install -r requirements.txt
./start.sh
```

## 📝 Lisans

MIT License - Ticari kullanım serbest
