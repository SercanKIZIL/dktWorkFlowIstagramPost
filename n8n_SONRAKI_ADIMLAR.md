# 🚀 n8n Sonraki Adımlar

## ✅ Giriş Yaptıktan Sonra

### 1️⃣ Workflow Import Et

n8n'de görsel workflow tasarlayabilirsin veya hazır olanı import edebilirsin.

**Mevcut Workflow'u Import Et:**
1. Sol menüden "Workflows" tıkla
2. "+ Add workflow" → "Import from File" tıkla
3. `n8n_workflow.json` dosyasını seç
4. Import et

### 2️⃣ Workflow'u Aktif Et

1. Import edilen workflow'u aç
2. Sağ üstte "Active" toggle'ını aç
3. ✅ Workflow artık çalışıyor!

### 3️⃣ Workflow'u Özelleştir

Görsel olarak düzenleyebilirsin:
- Node'ları ekle/çıkar
- Bağlantıları değiştir
- Ayarları yapılandır

## 📊 Workflow Nedir?

Workflow = İş akışı

```
Telegram → AI → Instagram
   ↓       ↓       ↓
Webhook  MCP    Post
```

## 🎯 Bizim Workflow'umuz

1. **Telegram Webhook** - Mesajları alır
2. **AI Post Üret** - MCP Server'a gönderir
3. **Başarı Kontrolü** - Başarılı mı kontrol eder
4. **AI İnceleme** - İçeriği gözden geçirir
5. **Uygun Kontrolü** - Paylaşım için uygun mu?
6. **Instagram Post** - Paylaşır

## 💡 İpuçları

### Node'ları Test Et
- Her node'u tek tek çalıştırabilirsin
- Sonuçları görebilirsin
- Hata varsa görebilirsin

### Workflow'u Düzenle
- Görsel arayüz çok kolay
- Drag & drop ile taşı
- Ayarları değiştir

### Log'ları İzle
- Her çalıştırmada log görürsün
- Ne yaptığını görebilirsin
- Hata ayıklayabilirsin

## 🔧 MCP Server Gerekli

Workflow çalışması için MCP Server çalışmalı:
- localhost:8000'de çalışır
- AI işlemlerini yapar
- Henüz başlatmadık

## 📋 Sonraki Adımlar

1. ✅ n8n'e giriş yap
2. ⏳ Workflow import et
3. ⏳ Workflow'u aktif et
4. ⏳ MCP Server'ı başlat
5. ⏳ Telegram bot'u bağla
6. ✅ Test et!

## 🎉 Hazır Olunca

Workflow çalışıyor:
- Telegram'a mesaj yazarsın
- n8n alır
- AI içerik üretir
- Instagram'a paylaşır
- ✅ Tamamlandı!
