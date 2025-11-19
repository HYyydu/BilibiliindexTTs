#!/usr/bin/env python3
"""
Optimization script for Mac users with 8GB RAM.

This script tests different configurations to find the best performance
on your Mac without requiring hardware upgrades.
"""

import os
import sys
import time
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_configuration(name, device, use_fast, num_beams, max_tokens, bucket_size):
    """Test a specific configuration."""
    try:
        from indextts.infer_v2 import IndexTTS2
        tts_class = IndexTTS2
    except ImportError:
        from indextts.infer import IndexTTS
        tts_class = IndexTTS
        use_fast = False
    
    print(f"\n{'='*70}")
    print(f"Testing: {name}")
    print(f"{'='*70}")
    print(f"  Device: {device}")
    print(f"  num_beams: {num_beams}")
    print(f"  use_fast: {use_fast}")
    print(f"  max_text_tokens_per_segment: {max_tokens}")
    if use_fast:
        print(f"  segments_bucket_max_size: {bucket_size}")
    
    # Initialize model
    print("\nLoading model...")
    start_load = time.time()
    
    try:
        tts = tts_class(
            cfg_path="checkpoints/config.yaml",
            model_dir="checkpoints",
            device=device,
            use_fp16=False,  # FP16 doesn't help on MPS
        )
        load_time = time.time() - start_load
        print(f"✅ Model loaded in {load_time:.2f} seconds")
        print(f"   Device: {tts.device}")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return None
    
    # Test with sample text
    test_text = "This is a test of the voice cloning system. It should generate speech quickly and accurately."
    audio_prompt = "examples/voice_01.wav"
    
    if not os.path.exists(audio_prompt):
        print(f"⚠️  Audio prompt not found: {audio_prompt}")
        print("   Using first available voice from examples/")
        examples_dir = "examples"
        for f in os.listdir(examples_dir):
            if f.startswith("voice_") and f.endswith(".wav"):
                audio_prompt = os.path.join(examples_dir, f)
                break
        if not os.path.exists(audio_prompt):
            print("❌ No voice files found in examples/")
            return None
    
    output_path = f"outputs/test_{name.replace(' ', '_').lower()}_{int(time.time())}.wav"
    os.makedirs("outputs", exist_ok=True)
    
    print(f"\nGenerating speech...")
    print(f"   Text: {test_text[:60]}...")
    
    start_gen = time.time()
    
    try:
        if use_fast and hasattr(tts, 'infer_fast'):
            tts.infer_fast(
                audio_prompt=audio_prompt,
                text=test_text,
                output_path=output_path,
                num_beams=num_beams,
                max_text_tokens_per_segment=max_tokens,
                segments_bucket_max_size=bucket_size,
            )
        elif hasattr(tts, 'infer_generator'):
            tts.infer_generator(
                spk_audio_prompt=audio_prompt,
                text=test_text,
                output_path=output_path,
                num_beams=num_beams,
                max_text_tokens_per_segment=max_tokens,
            )
        else:
            tts.infer(
                audio_prompt=audio_prompt,
                text=test_text,
                output_path=output_path,
                num_beams=num_beams,
            )
        
        gen_time = time.time() - start_gen
        
        # Get audio duration
        try:
            import torchaudio
            audio_tensor, sr = torchaudio.load(output_path)
            duration = audio_tensor.shape[-1] / sr
            rtf = gen_time / duration if duration > 0 else None
        except:
            duration = None
            rtf = None
        
        print(f"\n✅ Results:")
        print(f"   Generation time: {gen_time:.2f} seconds")
        if duration:
            print(f"   Audio duration: {duration:.2f} seconds")
            if rtf:
                print(f"   RTF: {rtf:.2f}x")
                if rtf < 1.0:
                    print(f"   ✅ Faster than real-time! ({1.0/rtf:.1f}x faster)")
                else:
                    print(f"   ⚠️  {rtf/1.0:.1f}x slower than real-time")
        
        return {
            "name": name,
            "device": device,
            "load_time": load_time,
            "generation_time": gen_time,
            "duration": duration,
            "rtf": rtf,
            "success": True,
        }
    
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        import traceback
        traceback.print_exc()
        return {
            "name": name,
            "device": device,
            "success": False,
            "error": str(e),
        }
    
    finally:
        # Clear cache if MPS
        if device == "mps" or (device is None and hasattr(tts, 'device') and tts.device == "mps"):
            try:
                import torch
                torch.mps.empty_cache()
            except:
                pass


def main():
    parser = argparse.ArgumentParser(
        description="Test different configurations for Mac optimization"
    )
    parser.add_argument(
        "--audio",
        type=str,
        default="examples/voice_01.wav",
        help="Path to audio prompt"
    )
    parser.add_argument(
        "--text",
        type=str,
        default=None,
        help="Custom text to test (default: uses built-in test text)"
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Only test recommended configurations"
    )
    parser.add_argument(
        "--cpu-only",
        action="store_true",
        help="Only test CPU mode (for 8GB Macs)"
    )
    
    args = parser.parse_args()
    
    print("\n" + "="*70)
    print("Mac Optimization Test Suite")
    print("="*70)
    print("\nThis script tests different configurations to find the best")
    print("performance on your Mac without hardware upgrades.\n")
    
    # Check if checkpoints exist
    if not os.path.exists("checkpoints/config.yaml"):
        print("❌ Error: Model checkpoints not found.")
        print("   Please make sure you're in the project root directory.")
        sys.exit(1)
    
    results = []
    
    # Test configurations
    configs = []
    
    if args.cpu_only:
        # CPU-only configurations for 8GB Macs
        configs = [
            ("CPU - Optimized (Recommended)", "cpu", True, 1, 60, 2),
            ("CPU - Fast Mode", "cpu", True, 1, 80, 4),
            ("CPU - Standard", "cpu", False, 1, 120, None),
        ]
    elif args.quick:
        # Quick test - only recommended configs
        configs = [
            ("MPS - Optimized (Recommended)", None, True, 1, 60, 2),
            ("CPU - Optimized (Fallback)", "cpu", True, 1, 60, 2),
        ]
    else:
        # Full test suite
        configs = [
            # MPS configurations (will auto-detect)
            ("MPS - Optimized (Recommended)", None, True, 1, 60, 2),
            ("MPS - Fast Mode", None, True, 1, 80, 4),
            ("MPS - Standard", None, False, 1, 120, None),
            
            # CPU configurations (fallback for 8GB)
            ("CPU - Optimized", "cpu", True, 1, 60, 2),
            ("CPU - Fast Mode", "cpu", True, 1, 80, 4),
            ("CPU - Standard", "cpu", False, 1, 120, None),
        ]
    
    for config in configs:
        result = test_configuration(*config)
        if result:
            results.append(result)
        
        # Wait between tests
        if config != configs[-1]:
            print("\nWaiting 3 seconds before next test...\n")
            time.sleep(3)
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    
    successful = [r for r in results if r.get("success")]
    
    if successful:
        # Sort by generation time
        successful.sort(key=lambda x: x.get("generation_time", float('inf')))
        
        print("\nBest Configurations (fastest first):\n")
        for i, result in enumerate(successful[:5], 1):
            print(f"{i}. {result['name']}")
            print(f"   Device: {result['device']}")
            print(f"   Time: {result.get('generation_time', 'N/A'):.2f} seconds")
            if result.get('rtf'):
                print(f"   RTF: {result['rtf']:.2f}x")
            print()
        
        fastest = successful[0]
        print(f"🏆 Fastest: {fastest['name']}")
        print(f"   Generation time: {fastest.get('generation_time', 'N/A'):.2f} seconds")
        
        if fastest.get('rtf') and fastest['rtf'] < 1.0:
            print(f"   ✅ Faster than real-time! ({1.0/fastest['rtf']:.1f}x faster)")
        
        print("\n💡 Recommendation:")
        if fastest['device'] == 'cpu':
            print("   Use CPU mode for stability on 8GB Mac:")
            print("   python webui.py --cpu")
        else:
            print("   MPS mode works! Use default settings.")
            print("   If you get OOM errors, switch to CPU mode.")
        
    else:
        print("\n❌ No successful configurations found.")
        print("   Check error messages above.")
    
    failed = [r for r in results if not r.get("success")]
    if failed:
        print(f"\n⚠️  {len(failed)} configuration(s) failed:")
        for result in failed:
            print(f"   - {result['name']}: {result.get('error', 'Unknown error')}")
    
    print("\n" + "="*70)
    print("For hardware upgrade recommendations, see HARDWARE_RECOMMENDATIONS.md")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

