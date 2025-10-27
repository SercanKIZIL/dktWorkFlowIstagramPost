# 📸 Instagram API Nasıl Alınır?

## 🎯 İki Yol Var:

### 1️⃣ Instagram Basic Display API (Kolay - Ama Sınırlı)
- Kişisel hesap paylaşımı için
- Kolay kurulum
- Az işlev

### 2️⃣ Instagram Graph API (Profesyonel - Önerilen)
- İş hesabı için
- Daha fazla özellik
- Daha profesyonel

## 🚀 Instagram Graph API (Önerilen)

### Adım 1: Facebook Developer Hesabı Oluştur
1. https://developers.facebook.com/ adresine git
2. "Get Started" tıkla
3. Facebook hesabınla giriş yap

### Adım 2: Meta App Oluştur
1. My Apps → Create App
2. App Type: "Business" seç
3. App Name: "Instagram Post Bot" (istediğin isim)
4. Create App tıkla

### Adım 3: Instagram Basic Display Ürünü Ekle
1. Dashboard'da "Add Product" tıkla
2. "Instagram Basic Display" bul
3. "Set Up" tıkla

### Adım 4: Instagram Hesabını Bağla
1. "Instagram App ID" ve "Instagram App Secret" al
2. Facebook App Settings → Basic
3. Instagram Product ID ekle

### Adım 5: Permissions Ayarla
1. Permissions: `instagram_basic`, `pages_show_list`
2. Token ile izin al

### Adım 6: Long-Lived Token Al
1. Access Token oluştur
2. 60 gün geçerli
3. Yenileme scripti yazabilirsin

## 📋 Gerekli Bilgiler

### Instagram App ID
```
App ID: 1234567890123456
```

### Instagram App Secret
```
App Secret: abc123def456...
```

### Access Token
```
Access Token: IGQWX...
```

## 🔧 .env Dosyasına Ekle

```env
INSTAGRAM_APP_ID=1234567890123456
INSTAGRAM_APP_SECRET=abc123def456...
INSTAGRAM_ACCESS_TOKEN=IGQWX...
```

## ⚠️ Önemli Notlar

### İş Hesabı Gerekli
- Kişisel hesap: Graph API kullanamaz
- İş hesabı: Graph API kullanabilir

### Hesap Dönüştürme
1. Instagram'da Settings → Account Type
2. Switch to Professional Account
3. Creator veya Business seç

### Rate Limits
- Instagram API limitleri var
- Günlük paylaşım sınırı
- Dikkatli kullan

## 🎯 Alternatif: Instagram Basic Display API

### Daha Kolay ama Sınırlı:

1. Facebook App oluştur
2. Instagram Basic Display ekle
3. OAuth flow yap
4. Token al

### Dezavantajlar:
- Sadece kendi hesabını paylaş
- Manuel onay gerekir
- Daha az işlev

## 📚 Kaynaklar

- Instagram Graph API Docs: https://developers.facebook.com/docs/instagram-api
- Instagram Basic Display: https://developers.facebook.com/docs/instagram-basic-display-api
- Meta Business: https://business.facebook.com/

## 💡 İpuçları

1. **Test Hesabı Kullan**
   - Üretimde test etmeden paylaşma
   - Yanlış içerik paylaşabilirsin

2. **Rate Limits Kontrol Et**
   - Günlük limit: ~25 post
   - Aşma riski var

3. **Token Yenileme**
   - Token süresi doluyor
   - Otomatik yenileme ekle

4. **Hata Yönetimi**
   - API hatalarını yakala
   - Fallback mekanizması ekle

## 🎓 Özet

**En kolay yol:**
1. Facebook Developer hesabı oluştur
2. Instagram Graph API app oluştur
3. App ID ve Secret al
4. Token oluştur
5. .env'e ekle

**Zor mu?**
- Biraz teknik
- Ama bir kere yapılır
- Sonra otomatik çalışır

**Sorun mu var?**
- Dokümantasyon: Meta Developer
- Yardım: Facebook Developer Community
- Alternatif: Instagram Basic Display (daha kolay)
