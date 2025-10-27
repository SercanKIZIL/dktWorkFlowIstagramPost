# 🌅 Yarın Devam Etme Rehberi

## 🚀 Hızlı Başlatma (5 Dakika)

### 1. Docker'ı Başlat
```bash
# Docker Desktop'u aç (Applications → Docker)
# Terminal'de kontrol et:
docker --version
```

### 2. n8n'i Başlat
```bash
cd /Users/sercankizil/Desktop/dktWorkFlowIstagramPost
docker-compose up -d
```

### 3. MCP Server'ı Başlat
```bash
python3 mcp_server.py &
```

### 4. Telegram Bot'u Başlat
```bash
python3 simple_bot.py
```

## ✅ Kontrol Et

- n8n: http://localhost:5678 (admin/admin123)
- MCP Server: http://localhost:8000
- Telegram Bot: @dktZelos_bot

## 📋 Yarın Yapılacaklar

1. **Telegram Bot Test**
   - Bot'a mesaj gönder
   - İçerik üretimi test et
   - Görsel üretimi test et

2. **Instagram API**
   - Instagram Developer hesabı aç
   - API credentials al
   - .env dosyasına ekle

3. **n8n Workflow**
   - Webhook'u Telegram'a bağla
   - Test workflow'u çalıştır

## 🎯 Hedef

Telegram → AI → Instagram otomasyonu tamamla!

## 📁 Önemli Dosyalar

- `simple_bot.py` - Telegram bot
- `mcp_server.py` - AI servisi
- `n8n_workflow.json` - Workflow
- `.env` - API anahtarları

## 🆘 Sorun Çıkarsa

1. Docker Desktop çalışıyor mu?
2. Portlar açık mı? (5678, 8000)
3. .env dosyası var mı?
4. Python paketleri yüklü mü?

Detaylar: `HIZLI_BASLATMA.md`
