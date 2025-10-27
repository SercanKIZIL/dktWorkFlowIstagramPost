# 🎯 Nasıl Kullanılır? (Çok Basit!)

## 🚀 Başlatma (2 Komut)

```bash
bash baslat.sh
```

**Bu kadar!** Sistem otomatik başlar:
- ✅ Docker kontrolü
- ✅ n8n başlatma
- ✅ MCP Server başlatma
- ✅ Telegram Bot başlatma

## 🛑 Durdurma

Terminal'de: **Ctrl+C**

Ya da:

```bash
bash durdur.sh
```

## 📱 Test Etme

1. Telegram'da @dktZelos_bot ara
2. Mesaj gönder
3. Bot içerik üretsin!
4. Paylaş ya da yeniden üret

## ⚠️ İlk Başlatmada

Eğer Docker Desktop kapalıysa:
1. Applications → Docker Desktop aç
2. Bekle (başlayana kadar)
3. `bash baslat.sh` tekrar çalıştır

## 📊 Kontrol

- n8n: http://localhost:5678
- MCP Server: http://localhost:8000
- Telegram: @dktZelos_bot

## 🆘 Sorun Çıkarsa

```bash
bash durdur.sh
bash baslat.sh
```

Tekrar başlatır!
