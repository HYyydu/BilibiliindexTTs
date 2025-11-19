#!/bin/bash
# Start IndexTTS2 WebUI in CPU mode to avoid MPS memory issues
# This is slower but more reliable when GPU memory is limited

echo "🚀 Starting IndexTTS2 WebUI in CPU mode..."
echo "   ⚠️  CPU mode is slower but avoids GPU memory issues"
echo ""

cd /Users/yuyan/BilibiliIndexTTS/index-tts
export PATH="$HOME/.local/bin:$PATH"

# Start with --cpu flag to force CPU mode
uv run webui.py --cpu
