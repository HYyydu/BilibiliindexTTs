#!/bin/bash
# Quick test script for voice registration

echo "Testing voice registration..."
echo ""

# Test with snowwhitetest.wav if it exists
if [ -f "snowwhitetest.wav" ]; then
    echo "Using snowwhitetest.wav"
    curl -X POST "http://localhost:8000/api/voice/register" \
      -F "user_id=test_user" \
      -F "audio=@snowwhitetest.wav"
elif [ -f "examples/voice_01.wav" ]; then
    echo "Using examples/voice_01.wav"
    curl -X POST "http://localhost:8000/api/voice/register" \
      -F "user_id=test_user" \
      -F "audio=@examples/voice_01.wav"
else
    echo "Error: No audio file found!"
    echo "Please create snowwhitetest.wav or use examples/voice_01.wav"
fi
