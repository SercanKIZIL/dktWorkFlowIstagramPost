#!/bin/bash

# Instagram AI Post Otomasyon - Durdurma Scripti
# Kullanım: bash durdur.sh

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "                    🛑 Sistem Durduruluyor..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# MCP Server'ı durdur
echo "1️⃣ MCP Server durduruluyor..."
pkill -f "python3 mcp_server.py"
echo "✅ MCP Server durduruldu"
echo ""

# Telegram Bot'u durdur
echo "2️⃣ Telegram Bot durduruluyor..."
pkill -f "python3 simple_bot.py"
echo "✅ Telegram Bot durduruldu"
echo ""

# n8n'i durdur
echo "3️⃣ n8n durduruluyor..."
docker-compose down
echo "✅ n8n durduruldu"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "                    ✅ Tüm Servisler Durduruldu"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

