# 🐳 Docker Desktop Kurulumu - macOS

## 📥 İndirme Linki
https://www.docker.com/products/docker-desktop/

## 📋 Adım Adım Kurulum

### 1️⃣ İndir
- Tarayıcıda Docker Desktop sitesine git
- "Download for Mac" butonuna tıkla
- "Mac with Apple chip" veya "Mac with Intel chip" seç
- .dmg dosyası indirilecek

### 2️⃣ Kur
- .dmg dosyasını aç
- Docker ikonunu Applications klasörüne sürükle
- Kurulum tamamlanacak

### 3️⃣ Başlat
- Applications klasöründen Docker'ı aç
- İlk açılışta:
  - Gerekli izinleri ver
  - Kullanım koşullarını kabul et
  - Docker Desktop açılacak

### 4️⃣ Kontrol Et
- Dock'ta Docker ikonu görünmeli
- Yeşil = Çalışıyor
- Gri = Durmuş

## ⏱️ Tahmini Süre
- İndirme: 2-5 dakika
- Kurulum: 1-2 dakika
- İlk başlatma: 2-3 dakika
- Toplam: ~10 dakika

## ✅ Kurulum Başarılı mı?

Terminal'de kontrol et:
```bash
docker --version
```

Docker sürümü görmeli:
```
Docker version 24.x.x
```

## ⚠️ Sorunlar

### İndirme çok yavaş
- İnternet bağlantını kontrol et
- Alternatif indirme linki dene

### Kurulum hatası
- macOS sürümünü kontrol et
- En az macOS 10.15 gerekli

### Docker açılmıyor
- Dock'ta Docker ikonuna sağ tıkla
- "Quit" de
- Tekrar aç

## 🎯 Sonraki Adım

Docker kurulduktan sonra:
1. Docker Desktop'u aç
2. Dock'ta yeşil ikon gör
3. Terminal'e dön
4. docker --version yaz
5. n8n'i başlatacağız!

## 📚 Detaylı Bilgi
https://docs.docker.com/desktop/install/mac/
