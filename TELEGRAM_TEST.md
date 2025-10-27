# 🤖 Telegram Bot Test Rehberi

## ✅ Bot Durumu

Bot: @dktZelos_bot
Status: Çalışıyor ✅

## 🧪 Nasıl Test Edilir?

### 1️⃣ Telegram'da Botu Bul
1. Telegram uygulamasını aç
2. Arama çubuğuna: `@dktZelos_bot` yaz
3. Botu bul ve başlat

### 2️⃣ Botun Mesajını Kontrol Et
Bot sana şunu demeli:
```
🎨 AI içerik + görsel üretimi için bir post fikri gönder!

Örnek: "Çocuklarda dil gelişimi"
```

### 3️⃣ Test Mesajı Gönder
Bir fikir yaz, örneğin:
```
Çocuklarda dil gelişimi
```

### 4️⃣ Botun Yanıtını Bekle
Bot şunları yapmalı:
1. "🤖 İçerik ve görsel üretiliyor..." mesajı
2. Bir görsel gönderir
3. İçerik önerir
4. Butonlar gösterir:
   - ✅ Paylaş
   - 🔄 Yeni İçerik
   - 🎨 Yeni Görsel
   - ❌ İptal

### 5️⃣ Butonları Test Et
- ✅ Paylaş: "Post paylaşıldı!" (simüle)
- 🔄 Yeni İçerik: Yeni içerik üretir
- 🎨 Yeni Görsel: Yeni görsel gönderir
- ❌ İptal: Oturumu sonlandırır

## 📊 Beklenen Davranış

### Başarılı Durum:
- ✅ Bot mesajları alır
- ✅ Yanıt verir
- ✅ Görsel gönderir
- ✅ Butonlar çalışır

### Sorun Durumları:
- ❌ Bot mesajları almıyor
- ❌ Yanıt vermiyor
- ❌ Hata mesajı gösteriyor

## 🔧 Sorun Giderme

### Bot Çalışmıyor mu?
```bash
# Botu yeniden başlat
pkill -f simple_bot.py
python3 simple_bot.py
```

### Mesajlar Almıyor mu?
- Botun online olduğunu kontrol et
- Bot'un durumu "online" olmalı
- Token doğru mu kontrol et

### Görsel Göndermiyor mu?
- Unsplash API sorunu olabilir
- İnternet bağlantısını kontrol et
- Log'lara bak

## 💡 İpuçları

1. **Botu Yeniden Başlat**
   ```bash
   /start
   ```

2. **Oturumu Temizle**
   - ❌ İptal butonuna tıkla
   - Veya yeni /start gönder

3. **Farklı Fikirler Dene**
   - "Dil terapisi"
   - "Konuşma egzersizleri"
   - "Çocuk gelişimi"

## 🎯 Test Senaryoları

### Senaryo 1: Basit Test
1. Botu başlat (/start)
2. Bir fikir gönder
3. Görseli kontrol et
4. İçeriği kontrol et
5. ✅ Paylaş butonuna tıkla

### Senaryo 2: Yeni İçerik
1. Bot çalışırken
2. 🔄 Yeni İçerik butonuna tıkla
3. Yeni içerik üretilmeli

### Senaryo 3: Yeni Görsel
1. Bot çalışırken
2. 🎨 Yeni Görsel butonuna tıkla
3. Yeni görsel gönderilmeli

## 📋 Test Sonuçları

### ✅ Başarılı:
- Tüm butonlar çalışıyor
- Görseller geliyor
- İçerikler üretiliyor

### ⚠️ Hata Var:
- Bana sorunu bildir
- Log'ları paylaş
- Yeniden başlatmayı dene

## 🎉 Hazır Olunca

Test başarılıysa:
- ✅ Telegram bot çalışıyor
- ✅ Görsel ve içerik üretiyor
- ✅ Onay mekanizması çalışıyor

Sonraki adım:
- OpenAI API ekle (gerçek AI için)
- Instagram API ekle (gerçek paylaşım için)
