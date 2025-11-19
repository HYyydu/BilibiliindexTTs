#!/usr/bin/env python3
"""
Extract audio_base64 from JSON response and save as WAV file.
Usage:
    python extract_audio_from_json.py <json_file> [output_file]
    OR
    echo '{"audio_base64": "..."}' | python extract_audio_from_json.py
"""

import json
import base64
import sys
from pathlib import Path

def extract_audio_from_json(json_input, output_path: str = "test_output.wav"):
    """Extract audio_base64 from JSON and save as WAV file."""
    try:
        # Parse JSON
        if isinstance(json_input, str):
            # Try to parse as JSON string
            try:
                data = json.loads(json_input)
            except json.JSONDecodeError:
                # Maybe it's a file path
                with open(json_input, 'r') as f:
                    data = json.load(f)
        else:
            data = json_input
        
        # Extract audio_base64
        if 'audio_base64' not in data:
            print("❌ No 'audio_base64' field found in JSON")
            print(f"   Available keys: {list(data.keys())}")
            sys.exit(1)
        
        base64_string = data['audio_base64']
        
        # Decode base64
        audio_data = base64.b64decode(base64_string)
        
        # Save to file
        output_file = Path(output_path)
        with open(output_file, "wb") as f:
            f.write(audio_data)
        
        print(f"✅ Audio extracted and saved to: {output_file.absolute()}")
        print(f"   File size: {len(audio_data)} bytes")
        
        # Show other info from JSON if available
        if 'duration' in data:
            print(f"   Duration: {data['duration']:.2f} seconds")
        if 'sample_rate' in data:
            print(f"   Sample rate: {data['sample_rate']} Hz")
        if 'text' in data:
            print(f"   Text: {data['text'][:50]}...")
        
        # Try to get audio info if torchaudio is available
        try:
            import torchaudio
            audio_tensor, sr = torchaudio.load(str(output_file))
            duration = audio_tensor.shape[-1] / sr
            print(f"   Verified sample rate: {sr} Hz")
            print(f"   Verified duration: {duration:.2f} seconds")
        except ImportError:
            pass
        except Exception:
            pass
        
        return output_file
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # File path provided
        json_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "test_output.wav"
        extract_audio_from_json(json_file, output_file)
    else:
        # Read from stdin
        json_input = sys.stdin.read().strip()
        if not json_input:
            print("❌ No JSON input provided")
            print("Usage: python extract_audio_from_json.py <json_file> [output_file]")
            print("   OR: echo '{\"audio_base64\": \"...\"}' | python extract_audio_from_json.py")
            sys.exit(1)
        extract_audio_from_json(json_input, "test_output.wav")

