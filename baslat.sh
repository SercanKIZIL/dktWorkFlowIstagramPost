#!/bin/bash

# Instagram AI Post Otomasyon - Başlatma Scripti
# Kullanım: bash baslat.sh

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "                    🚀 DKT Instagram AI Bot Başlatılıyor..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 1. Docker kontrolü
echo "1️⃣ Docker kontrol ediliyor..."
if ! docker --version &> /dev/null; then
    echo "❌ Docker bulunamadı! Docker Desktop'u açtığınızdan emin olun."
    exit 1
fi
echo "✅ Docker çalışıyor"
echo ""

# 2. Docker Desktop kontrolü
echo "2️⃣ Docker Desktop kontrol ediliyor..."
if ! docker ps &> /dev/null; then
    echo "❌ Docker Desktop çalışmıyor! Docker Desktop'u açın."
    exit 1
fi
echo "✅ Docker Desktop aktif"
echo ""

# 3. n8n başlatma
echo "3️⃣ n8n başlatılıyor..."
docker-compose up -d
sleep 3
echo "✅ n8n başlatıldı: http://localhost:5678"
echo ""

# 4. MCP Server başlatma
echo "4️⃣ MCP Server başlatılıyor..."
python3 mcp_server.py &
sleep 2
echo "✅ MCP Server başlatıldı: http://localhost:8000"
echo ""

# 5. Telegram Bot başlatma
echo "5️⃣ Telegram Bot başlatılıyor..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "                    ✅ Sistem Hazır!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 Servisler:"
echo "  • n8n: http://localhost:5678 (admin/admin123)"
echo "  • MCP Server: http://localhost:8000"
echo "  • Telegram Bot: @dktZelos_bot"
echo ""
echo "💬 Telegram'dan bot'a mesaj göndererek test edebilirsin!"
echo ""
echo "🛑 Durdurmak için: Ctrl+C"
echo ""

# Bot'u başlat
python3 simple_bot.py

