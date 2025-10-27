# 🚀 Docker Desktop'u Başlatma

## 📋 Adımlar

### 1️⃣ Docker Desktop'u Bul
- Applications klasörünü aç
- "Docker" veya "Docker Desktop" ara
- Çift tıkla

### 2️⃣ İlk Açılış
- İlk defa açıyorsan:
  - Kullanım koşullarını kabul et
  - Kurulum tamamlanana kadar bekle (5-10 dakika)
  - Docker Desktop açılacak

### 3️⃣ Docker Desktop Açık mı?
Dock'ta (alt kısımda) Docker ikonu var mı?
- ✅ Yeşil = Çalışıyor
- ⚪ Gri = Durmuş

### 4️⃣ Terminal Komutları Çalıştır
Docker Desktop açıldıktan sonra:

```bash
# Kontrol et
docker --version

# n8n'i başlat
docker-compose up -d

# Tarayıcıda aç
open http://localhost:5678
```

## ⚠️ Sorun Giderme

### Docker ikonu yok mu?
- Applications klasöründe ara
- Belki çöp kutusunda? Geri getir

### Terminal'de docker komutu yok mu?
- Docker Desktop'u tamamen kapat
- Tekrar aç
- Terminal'i kapat ve tekrar aç

### Hata mı alıyorsun?
```bash
# Docker durumunu kontrol et
ps aux | grep -i docker

# Docker Desktop'u yeniden başlat
killall Docker && open -a Docker
```

## 🎯 Başarılı mı?

Docker Desktop açık olduğunda:
- Dock'ta yeşil ikon görürsün
- Terminal'de `docker --version` çalışır
- n8n'i başlatabilirsin

## 📞 Yardım

Sorun olursa:
1. Docker Desktop'u tamamen kapat
2. Yeniden aç
3. Terminal'i yeniden başlat
4. Tekrar dene
