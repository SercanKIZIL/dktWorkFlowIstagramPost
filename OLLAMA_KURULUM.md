# Ollama Kurulum Rehberi

## 🎯 Neden Ollama?
- ✅ **Tamamen ücretsiz** - Hiçbir API ücreti yok
- ✅ **Local çalışır** - İnternet gerektirmez
- ✅ **Gizlilik** - Verileriniz hiçbir yere gitmez
- ✅ **Sınırsız kullanım** - İstediğiniz kadar kullanın

## 🚀 Hızlı Kurulum

### 1. Docker ile Otomatik Kurulum
```bash
# Sistem başlatıldığında Ollama otomatik çalışır
./baslat.sh
```

### 2. Ollama Modelini İndir
```bash
# Llama3.2 modelini indir (yaklaşık 2GB)
docker exec instagram-ai-ollama ollama pull llama3.2

# Alternatif modeller:
docker exec instagram-ai-ollama ollama pull mistral
docker exec instagram-ai-ollama ollama pull llama3
```

### 3. Model Durumunu Kontrol Et
```bash
# İndirilen modelleri listele
docker exec instagram-ai-ollama ollama list

# Model çalışıyor mu test et
docker exec instagram-ai-ollama ollama run llama3.2 "Merhaba"
```

## 📋 .env Dosyası Ayarları

```env
# AI Provider seçimi
AI_PROVIDER=ollama          # 'ollama' veya 'openai'
AI_MODEL=llama3.2          # Ollama model adı
OLLAMA_BASE_URL=http://localhost:11434
```

## 🔄 OpenAI'den Ollama'ya Geçiş

### Şu Anki Durum (OpenAI):
```env
AI_PROVIDER=openai
AI_MODEL=gpt-4
OPENAI_API_KEY=sk-...
```

### Yeni Durum (Ollama):
```env
AI_PROVIDER=ollama
AI_MODEL=llama3.2
# OPENAI_API_KEY artık gerekli değil!
```

## 💡 Önerilen Modeller

### Küçük ve Hızlı (2-4GB RAM):
- `llama3.2` - En iyi seçenek ✅
- `mistral` - Hızlı ve kaliteli
- `phi3` - Çok küçük

### Orta Boyut (4-8GB RAM):
- `llama3` - Daha iyi kalite
- `mixtral` - Çok iyi performans

### Büyük ve Güçlü (8GB+ RAM):
- `llama3:70b` - En iyi kalite
- `mistral-nemo` - Çok güçlü

## 🎯 Kullanım

Sistem otomatik olarak Ollama'yı kullanır. Hiçbir kod değişikliği gerekmez!

**OpenAI'ye geri dönmek için:**
```env
AI_PROVIDER=openai
AI_MODEL=gpt-4
```

## ⚠️ İlk Kullanım

İlk kullanımda Ollama modeli indirecek (2-5 dakika sürebilir). 
İndirme tamamlandıktan sonra sistem normal çalışır.

## 📊 Maliyet Karşılaştırması

**OpenAI:**
- GPT-4: $0.03/1K token (yaklaşık 750 kelime)
- Aylık maliyet: $50-200+

**Ollama:**
- Maliyet: $0 (ücretsiz!)
- Sınırsız kullanım
- Tek seferlik: RAM kullanımı

## 🔧 Sorun Giderme

### Model bulunamıyor:
```bash
docker exec instagram-ai-ollama ollama pull llama3.2
```

### Ollama çalışmıyor:
```bash
docker restart instagram-ai-ollama
docker logs instagram-ai-ollama
```

### Yavaş çalışıyor:
- Daha küçük model kullan (llama3.2 → mistral)
- RAM'i artır
- GPU varsa GPU desteği ekle

## ✅ Avantajlar

1. **Ücretsiz** - Hiçbir API ücreti yok
2. **Local** - Verileriniz hiçbir yere gitmez
3. **Hızlı** - Local olduğu için çok hızlı
4. **Özel** - Kendi bilgisayarınızda çalışır
5. **Sınırsız** - İstediğiniz kadar kullanın

## 🎓 Özet

**Ollama kullanmak için:**
1. `AI_PROVIDER=ollama` ayarla
2. Model indir: `ollama pull llama3.2`
3. Sistem başlat: `./baslat.sh`
4. Kullan! ✅

**OpenAI'ye geri dönmek için:**
1. `AI_PROVIDER=openai` ayarla
2. `OPENAI_API_KEY` ekle
3. Sistem başlat: `./baslat.sh`
