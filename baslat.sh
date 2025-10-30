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

# 3. n8n ve Ollama başlatma
echo "3️⃣ Servisler başlatılıyor..."
docker-compose up -d
sleep 5
echo "✅ Servisler başlatıldı"
echo ""

# 4. Ollama kontrolü ve model indirme
echo "4️⃣ Ollama modeli kontrol ediliyor..."
if docker ps | grep -q instagram-ai-ollama; then
    # Ollama modeli var mı kontrol et
    if ! docker exec instagram-ai-ollama ollama list 2>/dev/null | grep -q llama3.2; then
        echo "⚠️  Llama3.2 modeli bulunamadı. İndiriliyor (2-5 dakika sürebilir)..."
        docker exec instagram-ai-ollama ollama pull llama3.2
        echo "✅ Model indirildi"
    else
        echo "✅ Llama3.2 modeli mevcut"
    fi
else
    echo "⚠️  Ollama container'ı bulunamadı"
fi
echo ""

# 5. n8n bilgisi
echo "5️⃣ n8n: http://localhost:5678"
echo ""

# 6. Telegram Bot bilgisi
echo "6️⃣ Telegram Bot Docker container içinde çalışıyor"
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

