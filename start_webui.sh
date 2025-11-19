#!/bin/bash
# Simple script to start IndexTTS2 WebUI in CPU mode
# This avoids the MPS memory error

cd /Users/yuyan/BilibiliIndexTTS/index-tts
export PATH="$HOME/.local/bin:$PATH"

echo "🚀 Starting IndexTTS2 WebUI in CPU mode..."
echo "   This will take 2-5 minutes to load models..."
echo ""

# Start with --cpu flag to force CPU mode and avoid MPS memory issues
uv run webui.py --cpu

