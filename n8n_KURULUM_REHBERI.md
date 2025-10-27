# 🚀 n8n Kurulum ve Aktif Etme Rehberi

## 📋 Önkoşullar
- Docker Desktop kurulu olmalı
- Proje klasöründe olmalısın

## 🎯 Adım Adım Kurulum

### 1️⃣ Docker Desktop'u Kontrol Et
```bash
docker --version
```

Eğer yoksa: https://www.docker.com/products/docker-desktop/

### 2️⃣ n8n'i Başlat
```bash
docker-compose up -d
```

Bu komut:
- n8n container'ını başlatır
- Port 5678'de açar
- Arka planda çalışır

### 3️⃣ n8n'e Eriş
Tarayıcıda aç:
```
http://localhost:5678
```

**Giriş Bilgileri:**
- Username: `admin`
- Password: `admin123`

### 4️⃣ Workflow Import Et
1. n8n dashboard'da "Workflows" tıkla
2. "Import from File" tıkla
3. `n8n_workflow.json` dosyasını seç
4. Import et

### 5️⃣ Workflow'u Aktif Et
1. Import edilen workflow'u aç
2. Sağ üstte "Active" toggle'ını aç
3. ✅ Hazır!

## 🧪 Test Et

### Manuel Test
```bash
curl -X POST http://localhost:5678/webhook/telegram-webhook \
  -H "Content-Type: application/json" \
  -d '{"message": {"text": "Test post fikri"}}'
```

### Telegram ile Test
1. Telegram bot'a mesaj gönder
2. n8n webhook dinliyor mu kontrol et
3. Workflow log'larına bak

## 🛠️ Sorun Giderme

### n8n açılmıyor
```bash
# Container durumunu kontrol et
docker ps

# Log'ları kontrol et
docker logs instagram-ai-n8n

# Yeniden başlat
docker-compose restart
```

### Port kullanımda
```bash
# Port'u kontrol et
lsof -i :5678

# Değiştir (docker-compose.yml'de)
ports:
  - "5679:5678"  # 5679 kullan
```

### Workflow çalışmıyor
1. n8n log'larına bak
2. Her node'u tek tek test et
3. MCP Server'ın çalıştığından emin ol

## 📊 Durum Kontrolü

### Tüm servisler çalışıyor mu?
```bash
docker ps
```

Görmeli:
- instagram-ai-n8n
- instagram-ai-mcp

### Log'ları izle
```bash
# n8n log'ları
docker logs -f instagram-ai-n8n

# MCP Server log'ları
docker logs -f instagram-ai-mcp
```

## 🎉 Başarılı!
n8n aktif ve hazır! Workflow çalışıyor.

## 🔄 Durdurma
```bash
docker-compose down
```

## 🔄 Yeniden Başlatma
```bash
docker-compose restart
```
