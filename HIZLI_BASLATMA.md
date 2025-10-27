# 🚀 Hızlı Başlatma - Docker ile n8n

## 📋 Adım Adım

### 1️⃣ Docker Desktop'u Aç
- Spotlight'ta "Docker" ara ve aç
- Veya Applications → Docker
- Dock'ta yeşil ikon görene kadar bekle

### 2️⃣ Docker'ı Kontrol Et
Terminal'de çalıştır:
```bash
docker --version
```

Docker sürümü görmeli:
```
Docker version 24.x.x
```

### 3️⃣ n8n'i Başlat
```bash
docker-compose up -d
```

Bu komut:
- n8n container'ını indirir (ilk sefer)
- Arka planda başlatır
- Port 5678'i açar

### 4️⃣ Durum Kontrolü
```bash
docker ps
```

Görmeli:
```
INSTAGRAM-AI-N8N
INSTAGRAM-AI-MCP
```

### 5️⃣ Tarayıcıda Aç
```bash
open http://localhost:5678
```

Giriş:
- Username: `admin`
- Password: `admin123`

### 6️⃣ Workflow Import Et
1. Sol menüden "Workflows" tıkla
2. "Import from File" tıkla
3. `n8n_workflow.json` seç
4. Import et
5. Workflow'u aç
6. Sağ üstte "Active" toggle'ı aç

## ✅ Hazır!

n8n artık çalışıyor ve Telegram mesajlarını dinliyor!

## 🔍 Sorun Giderme

### docker komutu çalışmıyor
```bash
# Docker Desktop'u tamamen kapat
killall Docker

# Tekrar aç
open -a Docker

# Terminal'i yeniden başlat
```

### Port zaten kullanımda
```bash
# Port'u kontrol et
lsof -i :5678

# Gerekirse docker-compose.yml'de değiştir
ports:
  - "5679:5678"  # 5679 kullan
```

### Container başlamıyor
```bash
# Log'ları kontrol et
docker logs instagram-ai-n8n

# Yeniden başlat
docker-compose restart
```
