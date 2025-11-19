#!/bin/bash
# Quick script to check if IndexTTS2 webui is ready

echo "Checking IndexTTS2 WebUI status..."
echo ""

# Check if process is running
if ps aux | grep -i "webui.py" | grep -v grep > /dev/null; then
    echo "✅ WebUI process is running"
else
    echo "❌ WebUI process is NOT running"
    exit 1
fi

# Check if port is listening
if lsof -i :7860 > /dev/null 2>&1; then
    echo "✅ Port 7860 is listening - WebUI is READY!"
    echo ""
    echo "🌐 Open your browser and visit:"
    echo "   http://127.0.0.1:7860"
    exit 0
else
    echo "⏳ Port 7860 is not listening yet - still loading models..."
    echo ""
    echo "💡 This is normal. Model loading can take 2-5 minutes on first run."
    echo "   Keep waiting or run this script again in 30 seconds."
    exit 1
fi

