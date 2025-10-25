# Product Requirements Document (PRD)
## Instagram AI Post Otomasyonu

### 📋 Proje Özeti
Dil konuşma terapisti için AI destekli Instagram post üretim otomasyonu. Telegram bot üzerinden fikir girişi, AI ile içerik + görsel üretimi, onay sistemi ve Instagram'a otomatik paylaşım.

---

## 🎯 Hedef Kullanıcı
- **Birincil**: Dil konuşma terapisti
- **İkincil**: İçerik üreticileri, terapistler, eğitimciler

---

## 💡 Problem Tanımı
1. Instagram içerik üretimi zaman alıcı
2. Her gün yeni içerik bulmak zor
3. Görsel tasarım gerektiriyor
4. Tutarlı içerik kalitesi korunmalı
5. Profesyonel görünüm önemli

---

## ✅ Çözüm
- Telegram bot üzerinden basit fikir girişi
- AI ile otomatik içerik üretimi
- AI ile otomatik görsel üretimi
- Onay sistemi ile kalite kontrolü
- Instagram'a otomatik paylaşım
- Modüler yapı ile kolay genişletme

---

## 🎨 Özellikler

### 1. Temel Özellikler ✅
- [x] Telegram bot kurulumu
- [x] Fikir girişi sistemi
- [x] Basit içerik üretimi
- [x] Basit görsel üretimi (Unsplash)
- [x] Onay/red sistemi
- [x] Simüle edilmiş Instagram paylaşımı

### 2. Gelişmiş Özellikler 🔄
- [ ] OpenAI entegrasyonu (içerik üretimi)
- [ ] DALL·E entegrasyonu (görsel üretimi)
- [ ] Instagram API entegrasyonu (gerçek paylaşım)
- [ ] n8n workflow entegrasyonu
- [ ] MCP server entegrasyonu
- [ ] Veritabanı yapısı (post geçmişi)
- [ ] İstatistik takibi
- [ ] A/B test özelliği

### 3. Gelecek Özellikler 📅
- [ ] Multi-language support
- [ ] Video içerik üretimi
- [ ] Otomatik hashtag optimizasyonu
- [ ] Zamanlama özelliği
- [ ] Çoklu hesap yönetimi
- [ ] Analitik dashboard
- [ ] Content calendar
- [ ] Post taslak sistemi
- [ ] Otomatik reply sistemleri

---

## 🏗️ Teknik Mimari

### Mevcut Yapı
```
├── simple_bot.py          # Basit Telegram Bot (çalışıyor)
├── telegram_bot.py        # Gelişmiş Bot (hazır)
├── ai_service.py          # OpenAI servis (hazır)
├── instagram_service.py   # Instagram API (hazır)
├── mcp_server.py          # MCP Server (hazır)
├── config.py              # Konfigürasyon
├── .env                   # Environment variables
└── requirements.txt       # Dependencies
```

### Sistem Akışı
```
1. Kullanıcı → Telegram Bot → Fikir
2. Bot → AI Service → İçerik + Görsel
3. Bot → Kullanıcı → Onay
4. Kullanıcı → Onay → Instagram Service → Paylaşım
```

---

## 🔑 API Entegrasyonları

### Mevcut
- ✅ Telegram Bot API
- ✅ Unsplash (placeholder görseller)

### Planlanan
- 🔄 OpenAI API (içerik + görsel)
- 🔄 Instagram Basic Display API
- 🔄 Instagram Graph API
- 🔄 n8n
- 🔄 MCP Protocol

---

## 📊 Veri Modeli

### Post Modeli
```python
{
    "id": "uuid",
    "user_id": "telegram_id",
    "idea": "fikir metni",
    "content": "üretilen içerik",
    "image_url": "görsel URL",
    "status": "draft/approved/published",
    "instagram_post_id": "instagram_id",
    "created_at": "timestamp",
    "published_at": "timestamp"
}
```

---

## 🔐 Güvenlik
- Environment variable'lar
- API key güvenliği
- Rate limiting
- Input validation
- Error handling

---

## 📈 Başarı Metrikleri
1. Günlük üretilen içerik sayısı
2. Onay oranı
3. Instagram engagement
4. Kullanıcı memnuniyeti
5. Sistem uptime

---

## 🚀 Deployment
- Local development: `python3 simple_bot.py`
- Production: TBD (cloud server, Docker)
- Monitoring: TBD
- Backup: TBD

---

## 📅 Timeline
- **Fase 1**: Temel bot (✅ Tamamlandı)
- **Fase 2**: AI entegrasyonu (🔄 Devam ediyor)
- **Fase 3**: Instagram entegrasyonu (📅 Planlandı)
- **Fase 4**: n8n + MCP (📅 Planlandı)

---

## 👥 Takım
- **Product Owner**: [İsim]
- **Developer**: [İsim]
- **Tester**: [İsim]

---

## 📝 Notlar
- Proje modüler yapıda
- Her özellik bağımsız olarak çalışabilir
- Test için basit bot kullanılabilir
- Production için tam özellikli bot hazır

---

**Son Güncelleme**: 2024-01-XX
**Versiyon**: 1.0.0
