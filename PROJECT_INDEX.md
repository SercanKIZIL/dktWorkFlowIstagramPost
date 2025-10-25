# Proje İndeks
## Instagram AI Post Otomasyonu

**Son Güncelleme**: 2024-01-XX  
**Versiyon**: 1.0.0  
**Durum**: 🟢 Aktif Geliştirme

---

## 📂 Dosya Yapısı

### 📄 Dokümantasyon
```
├── README.md              # Proje genel bilgileri
├── PRD.md                 # Product Requirements Document
├── TODO.md                # Yapılacaklar listesi
├── PROJECT_INDEX.md       # Bu dosya - proje indeksi
├── KULLANIM_KILAVUZU.md  # Kullanım kılavuzu
└── .gitignore            # Git ignore dosyası
```

### 🤖 Bot Dosyaları
```
├── simple_bot.py         # ⭐ ÇALIŞIYOR - Basit Telegram Bot
├── telegram_bot.py       # Gelişmiş Telegram Bot (hazır)
├── config.py             # Konfigürasyon dosyası
└── main.py               # Ana uygulama entry point
```

### 🧠 Servis Dosyaları
```
├── ai_service.py         # AI servis (OpenAI)
├── instagram_service.py  # Instagram API servis
└── mcp_server.py         # MCP Server
```

### ⚙️ Konfigürasyon
```
├── .env                  # Environment variables (güvenlik)
├── requirements.txt      # Python bağımlılıkları
├── docker-compose.yml    # Docker compose (n8n)
├── Dockerfile            # Docker image
└── setup.py              # Kurulum scripti
```

### 🧪 Test & Utility
```
├── test_system.py        # Sistem test scripti
└── start.sh             # Başlatma scripti
```

### 🔄 Otomasyon
```
└── n8n_workflow.json     # n8n workflow tanımı
```

---

## 🎯 Dosya Açıklamaları

### Basit Bot (simple_bot.py)
**Durum**: ✅ Çalışıyor  
**Açıklama**: OpenAI olmadan çalışan basit Telegram bot. Unsplash görselleri kullanır.

**Özellikler**:
- Fikir girişi
- Basit içerik üretimi (template-based)
- Görsel üretimi (Unsplash)
- Onay/red sistemi
- Simüle edilmiş Instagram paylaşımı

**Kullanım**: `python3 simple_bot.py`

### Gelişmiş Bot (telegram_bot.py)
**Durum**: ⚠️ Hazır ama test edilmedi  
**Açıklama**: Tam özellikli Telegram bot. OpenAI ve Instagram entegrasyonu ile çalışır.

**Özellikler**:
- OpenAI içerik üretimi
- DALL·E görsel üretimi
- Gerçek Instagram paylaşımı
- Gelişmiş hata yönetimi

**Kullanım**: OpenAI key'ler eklenince aktif olacak

### AI Servis (ai_service.py)
**Durum**: ⚠️ Hazır ama test edilmedi  
**Açıklama**: OpenAI API entegrasyonu. İçerik ve görsel üretimi.

**Fonksiyonlar**:
- `generate_post_content()` - İçerik üretimi
- `review_content()` - İçerik inceleme

**Bağımlılıklar**: OpenAI API key

### Instagram Servis (instagram_service.py)
**Durum**: ⚠️ Hazır ama test edilmedi  
**Açıklama**: Instagram API entegrasyonu. Post paylaşımı ve istatistikler.

**Fonksiyonlar**:
- `post_to_instagram()` - Post paylaşımı
- `get_instagram_insights()` - İstatistikler

**Bağımlılıklar**: Instagram API credentials

### MCP Server (mcp_server.py)
**Durum**: ⚠️ Hazır ama çalışmıyor  
**Açıklama**: FastAPI tabanlı MCP server. AI ve Instagram servislerini expose eder.

**Endpoint'ler**:
- `POST /generate-post` - İçerik üretimi
- `POST /review-content` - İçerik inceleme
- `POST /post-to-instagram` - Instagram paylaşımı
- `GET /health` - Health check

### Config (config.py)
**Durum**: ✅ Çalışıyor  
**Açıklama**: Tüm konfigürasyon değerlerini yönetir.

**Değerler**:
- Telegram Bot Token
- OpenAI API Key
- Instagram API Credentials
- MCP Server URL

### Environment (.env)
**Durum**: ✅ Mevcut  
**Açıklama**: Hassas bilgiler (API key'ler). Git'e commit edilmemeli.

**İçerik**:
- Telegram Bot Token ✅ (eklendi)
- OpenAI API Key ⚠️ (bekliyor)
- Instagram Credentials ⚠️ (bekliyor)

---

## 🔄 Akış Diyagramları

### Basit Bot Akışı
```
Kullanıcı → Fikir
    ↓
Bot → Template İçerik Üret
    ↓
Bot → Unsplash Görsel Seç
    ↓
Bot → Kullanıcıya Göster
    ↓
Kullanıcı → Onay/Red
    ↓
Onay → Simüle Edilmiş Paylaşım
```

### Gelişmiş Bot Akışı
```
Kullanıcı → Fikir
    ↓
Bot → OpenAI → İçerik Üret
    ↓
Bot → DALL·E → Görsel Üret
    ↓
Bot → AI İnceleme
    ↓
Bot → Kullanıcıya Göster
    ↓
Kullanıcı → Onay/Red
    ↓
Onay → Instagram API → Gerçek Paylaşım
```

---

## 🔑 Kritik Dosyalar

### 1. simple_bot.py (ŞU AN KULLANILAN)
- En basit versiyon
- OpenAI yok
- Çalışıyor ve test edilebilir

### 2. .env (GİZLİ BİLGİLER)
- API key'ler
- Git ignore'da
- Manuel güncellenebilir

### 3. config.py (KONFİGÜRASYON)
- Tüm ayarları yönetir
- .env dosyasını okur

### 4. requirements.txt (BAĞIMLILIKLAR)
- Python paketleri
- Kurulum için gerekli

---

## 🚦 Durum Tablosu

| Dosya | Durum | Açıklama |
|-------|-------|----------|
| simple_bot.py | 🟢 Çalışıyor | Basit bot aktif |
| telegram_bot.py | 🟡 Hazır | OpenAI key bekliyor |
| ai_service.py | 🟡 Hazır | Test edilmedi |
| instagram_service.py | 🟡 Hazır | Test edilmedi |
| mcp_server.py | 🟡 Hazır | Çalışmıyor |
| config.py | 🟢 Çalışıyor | Config yönetimi |
| .env | 🟢 Mevcut | API key'ler |
| PRD.md | 🟢 Hazır | Dokümantasyon |
| TODO.md | 🟢 Hazır | Görev listesi |

---

## 📝 Önemli Notlar

### Dosya İlişkileri
- `simple_bot.py` → `config.py` → `.env`
- `telegram_bot.py` → `ai_service.py` + `instagram_service.py`
- Tüm bot'lar → `config.py` → `.env`

### Güvenlik
- `.env` dosyası git'e commit edilmemeli
- API key'ler güvende tutulmalı
- Config.py environment'ı okur

### Geliştirme Sırası
1. ✅ Basit bot (ÇALIŞIYOR)
2. ⏳ OpenAI entegrasyonu
3. ⏳ Instagram entegrasyonu
4. ⏳ Gelişmiş bot geçişi
5. ⏳ n8n + MCP

---

## 🔍 Hızlı Referans

### Bot Başlatma
```bash
# Basit bot (şu an çalışan)
python3 simple_bot.py

# Gelişmiş bot (OpenAI key gerektirir)
python3 telegram_bot.py

# Tüm servisleri başlat
./start.sh
```

### API Key Ekleme
```bash
# .env dosyasını düzenle
nano .env

# OpenAI API key ekle
OPENAI_API_KEY=sk-...

# Instagram credentials ekle
INSTAGRAM_ACCESS_TOKEN=...
```

### Test
```bash
# Sistem testi
python3 test_system.py

# Manuel test
# Telegram'da @dktZelos_bot bul ve /start
```

---

## 📞 Yardım

### Sorun Çözme
1. `simple_bot.py` çalışıyor mu? → `ps aux | grep simple_bot`
2. `.env` dosyası var mı? → `ls -la .env`
3. API key'ler doğru mu? → `cat .env`
4. Bot log'ları → Terminal output

### Yeni Özellik Ekleme
1. İlgili servis dosyasını aç
2. Yeni fonksiyon ekle
3. Bot dosyasında çağır
4. Test et

---

**Proje Durumu**: Modüler yapıda, her dosya bağımsız çalışabilir  
**Şu An Aktif**: simple_bot.py  
**Sıradaki Adım**: OpenAI API key ekleme
