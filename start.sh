#!/bin/bash

echo "🚀 Instagram AI Post Otomasyonu Başlatılıyor..."

# Environment dosyası kontrolü
if [ ! -f ".env" ]; then
    echo "❌ .env dosyası bulunamadı!"
    echo "Lütfen .env dosyasını oluşturun ve gerekli değerleri doldurun."
    exit 1
fi

# Python bağımlılıkları kontrolü
echo "📦 Python bağımlılıkları kontrol ediliyor..."
python3 -c "import telegram, openai, fastapi" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Bağımlılıklar yükleniyor..."
    pip3 install -r requirements.txt
fi

# MCP Server başlat
echo "🔧 MCP Server başlatılıyor..."
python3 mcp_server.py &
MCP_PID=$!

# Telegram Bot başlat
echo "🤖 Telegram Bot başlatılıyor..."
python3 telegram_bot.py &
BOT_PID=$!

# n8n başlat (Docker ile)
echo "🔄 n8n başlatılıyor..."
docker-compose up -d n8n

echo "✅ Tüm servisler başlatıldı!"
echo ""
echo "📱 Telegram Bot: Aktif"
echo "🔧 MCP Server: http://localhost:8000"
echo "🔄 n8n: http://localhost:5678"
echo ""
echo "🛑 Durdurmak için Ctrl+C basın"

# Temizlik fonksiyonu
cleanup() {
    echo "🛑 Servisler kapatılıyor..."
    kill $MCP_PID $BOT_PID 2>/dev/null
    docker-compose down
    exit 0
}

# Signal yakalama
trap cleanup SIGINT SIGTERM

# Bekle
wait
