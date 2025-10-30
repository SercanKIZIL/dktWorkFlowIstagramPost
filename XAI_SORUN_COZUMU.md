# xAI API Sorunu ve Çözümü

## ❌ Sorun
xAI API kredi gerektiriyor. Hesapta kredi yok.

**Hata mesajı:**
```
Your newly created teams doesn't have any credits yet. 
You can purchase credits on https://console.x.ai/...
```

## ✅ Çözüm Seçenekleri

### 1. Groq API (Önerilen - Ücretsiz)
- ✅ Ücretsiz tier var (günde 14,400 istek)
- ✅ Çok hızlı
- ✅ OpenAI uyumlu API

**Kurulum:**
1. https://console.groq.com/ adresine git
2. Hesap oluştur (ücretsiz)
3. API key oluştur
4. `.env` dosyasını güncelle:

```env
AI_PROVIDER=groq
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
AI_MODEL=llama-3.1-70b-versatile
```

### 2. xAI'ye Kredi Ekle
- ❌ Ücretli
- xAI Console'dan kredi satın al
- Daha pahalı

### 3. OpenAI API
- ❌ Ücretli ($50-200+/ay)
- En iyi kalite
- En pahalı seçenek

## 🎯 Öneri

**Groq API kullan:**
- Tamamen ücretsiz
- Çok hızlı
- Kolay kurulum
- Herkes kullanabilir

**Yapılacaklar:**
1. https://console.groq.com/ adresine git
2. API key al
3. `.env` dosyasını güncelle
4. `./baslat.sh` ile başlat

## 📝 Hızlı Geçiş

```bash
# .env dosyasını düzenle
AI_PROVIDER=groq
GROQ_API_KEY=groq_key_buraya
AI_MODEL=llama-3.1-70b-versatile

# Container'ı yeniden başlat
docker-compose restart mcp-server
```
