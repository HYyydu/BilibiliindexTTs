#!/usr/bin/env python3
"""
Quick script to extract audio from the /api/chat/voice response.
Usage: python extract_response_audio.py
Then paste the JSON response and press Ctrl+D (or Ctrl+Z on Windows)
"""

import json
import base64
import sys
from pathlib import Path
from datetime import datetime

def main():
    print("Paste the JSON response (press Ctrl+D or Ctrl+Z when done):")
    print("-" * 60)
    
    try:
        json_input = sys.stdin.read().strip()
        
        # Try to parse JSON
        try:
            data = json.loads(json_input)
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON: {e}")
            sys.exit(1)
        
        # Extract audio_base64
        if 'audio_base64' not in data:
            print("❌ No 'audio_base64' field found in JSON")
            print(f"   Available keys: {list(data.keys())}")
            sys.exit(1)
        
        base64_string = data['audio_base64']
        
        # Decode base64
        audio_data = base64.b64decode(base64_string)
        
        # Generate output filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = Path(f"outputs/chat_voice_{timestamp}.wav")
        output_file.parent.mkdir(exist_ok=True)
        
        # Save to file
        with open(output_file, "wb") as f:
            f.write(audio_data)
        
        print("-" * 60)
        print(f"✅ Audio extracted and saved to: {output_file.absolute()}")
        print(f"   File size: {len(audio_data):,} bytes ({len(audio_data)/1024:.1f} KB)")
        
        # Show text if available
        if 'text' in data:
            print(f"   Text: {data['text']}")
        
        # Try to get audio info if torchaudio is available
        try:
            import torchaudio
            audio_tensor, sr = torchaudio.load(str(output_file))
            duration = audio_tensor.shape[-1] / sr
            print(f"   Sample rate: {sr} Hz")
            print(f"   Duration: {duration:.2f} seconds")
        except ImportError:
            print("   (Install torchaudio to see audio details)")
        except Exception as e:
            print(f"   (Could not read audio: {e})")
        
        print(f"\n🎵 You can play it with: open {output_file}")
        
    except KeyboardInterrupt:
        print("\n❌ Cancelled")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()


