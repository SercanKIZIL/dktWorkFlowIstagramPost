# 🚀 n8n Kurulumu - Alternatif Yöntem (Docker Olmadan)

## ⚠️ Docker Gerekli!
n8n Docker ile çalışır. Önce Docker kurmalısın.

## 📥 Docker Desktop Kur

### macOS için:
1. https://www.docker.com/products/docker-desktop/ adresine git
2. "Download for Mac" tıkla
3. .dmg dosyasını indir
4. Kur ve başlat

### Kurulum Sonrası:
```bash
docker --version
# Docker version 24.x.x gibi bir şey görmeli
```

## 🎯 Sonra Normal Adımları Takip Et

Bak: `n8n_KURULUM_REHBERI.md`

## 🚀 Hızlı Başlatma (Docker Kurulduktan Sonra)

```bash
# 1. Proje klasörüne git
cd /Users/sercankizil/Desktop/dktWorkFlowIstagramPost

# 2. n8n'i başlat
docker-compose up -d

# 3. Tarayıcıda aç
open http://localhost:5678

# 4. Giriş yap
# Username: admin
# Password: admin123
```

## 📊 Durum Kontrolü

```bash
# Çalışıyor mu?
docker ps

# Log'ları izle
docker logs -f instagram-ai-n8n
```

## ❓ Sorular

**Docker çok ağır mı?**
- Evet, biraz bellek kullanır (~2GB)
- Ancak n8n için gerekli

**Alternatif var mı?**
- n8n'i npx ile de çalıştırabilirsin
- Ama Docker daha kolay

## 🎯 SONRAKI ADIM

1. Docker Desktop kur (yukarıdaki linkten)
2. Docker Desktop'u başlat
3. Terminal'e dön
4. `docker-compose up -d` çalıştır
5. http://localhost:5678 aç
6. ✅ n8n hazır!
