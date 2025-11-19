#!/usr/bin/env python3
"""
Quick script to decode base64 audio and save as WAV file.
Usage:
    python decode_audio.py <base64_string> [output_file]
    OR
    python decode_audio.py  # Will prompt for base64 string
"""

import base64
import sys
from pathlib import Path

def decode_base64_audio(base64_string: str, output_path: str = "test_output.wav"):
    """Decode base64 audio string and save as WAV file."""
    try:
        # Decode base64
        audio_data = base64.b64decode(base64_string)
        
        # Save to file
        output_file = Path(output_path)
        with open(output_file, "wb") as f:
            f.write(audio_data)
        
        print(f"✅ Audio decoded and saved to: {output_file.absolute()}")
        print(f"   File size: {len(audio_data)} bytes")
        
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
            print(f"   (Could not read audio info: {e})")
        
        return output_file
    except Exception as e:
        print(f"❌ Error decoding audio: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        base64_string = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "test_output.wav"
    else:
        print("Enter base64 audio string (or paste from API response):")
        print("(Press Enter after pasting, then Ctrl+D to finish)")
        base64_string = sys.stdin.read().strip()
        output_file = "test_output.wav"
    
    if not base64_string:
        print("❌ No base64 string provided")
        sys.exit(1)
    
    decode_base64_audio(base64_string, output_file)

