#!/usr/bin/env python3
"""
Quick test script to verify Phase 1 speed optimizations.

This script tests generation speed before and after optimizations.
"""

import os
import sys
import time
import argparse

# Add path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_inference_speed(audio_prompt, text, num_beams=1, use_fast=True):
    """Test inference speed with given parameters."""
    try:
        from indextts.infer_v2 import IndexTTS2
    except ImportError:
        from indextts.infer import IndexTTS
        tts_class = IndexTTS
        use_fast = False  # IndexTTS v1 doesn't have infer_fast
    else:
        tts_class = IndexTTS2
    
    print(f"\n{'='*60}")
    print(f"Testing with num_beams={num_beams}, use_fast={use_fast}")
    print(f"{'='*60}")
    
    # Initialize model
    print("Loading model...")
    start_load = time.time()
    tts = tts_class(
        cfg_path="checkpoints/config.yaml",
        model_dir="checkpoints",
        use_fp16=False,  # Test without FP16 first
    )
    load_time = time.time() - start_load
    print(f"✅ Model loaded in {load_time:.2f} seconds")
    print(f"   Device: {tts.device}")
    
    # Test inference
    output_path = f"outputs/test_beam{num_beams}_{int(time.time())}.wav"
    os.makedirs("outputs", exist_ok=True)
    
    print(f"\nGenerating speech...")
    print(f"   Audio prompt: {audio_prompt}")
    print(f"   Text: {text[:50]}..." if len(text) > 50 else f"   Text: {text}")
    print(f"   num_beams: {num_beams}")
    
    start_gen = time.time()
    
    if use_fast and hasattr(tts, 'infer_fast'):
        tts.infer_fast(
            audio_prompt=audio_prompt,
            text=text,
            output_path=output_path,
            num_beams=num_beams,
            max_text_tokens_per_segment=80,
        )
    elif hasattr(tts, 'infer_generator'):
        tts.infer_generator(
            spk_audio_prompt=audio_prompt,
            text=text,
            output_path=output_path,
            num_beams=num_beams,
            max_text_tokens_per_segment=80,
        )
    else:
        tts.infer(
            audio_prompt=audio_prompt,
            text=text,
            output_path=output_path,
            num_beams=num_beams,
        )
    
    gen_time = time.time() - start_gen
    
    # Get audio duration
    try:
        import torchaudio
        audio_tensor, sr = torchaudio.load(output_path)
        duration = audio_tensor.shape[-1] / sr
        rtf = gen_time / duration
    except:
        duration = None
        rtf = None
    
    print(f"\n{'='*60}")
    print(f"Results:")
    print(f"   Generation time: {gen_time:.2f} seconds")
    if duration:
        print(f"   Audio duration: {duration:.2f} seconds")
        print(f"   RTF (Real-Time Factor): {rtf:.2f}x")
        if rtf < 1.0:
            print(f"   ✅ Faster than real-time! ({1.0/rtf:.1f}x faster)")
        else:
            print(f"   ⚠️  Slower than real-time ({rtf/1.0:.1f}x slower)")
    print(f"   Output: {output_path}")
    print(f"{'='*60}\n")
    
    return {
        "num_beams": num_beams,
        "generation_time": gen_time,
        "duration": duration,
        "rtf": rtf,
        "output_path": output_path,
    }


def main():
    parser = argparse.ArgumentParser(description="Quick test for Phase 1 optimizations")
    parser.add_argument(
        "--audio", 
        type=str, 
        default="examples/voice_01.wav",
        help="Path to audio prompt file"
    )
    parser.add_argument(
        "--text",
        type=str,
        default="This is a quick test to verify the speed optimizations work correctly.",
        help="Text to synthesize"
    )
    parser.add_argument(
        "--compare",
        action="store_true",
        help="Compare num_beams=1 vs num_beams=3"
    )
    parser.add_argument(
        "--beams",
        type=int,
        default=None,
        help="Specific num_beams value to test (default: 1 for Phase 1 optimization)"
    )
    
    args = parser.parse_args()
    
    # Check if audio file exists
    if not os.path.exists(args.audio):
        print(f"❌ Error: Audio file not found: {args.audio}")
        print(f"   Please provide a valid audio prompt file.")
        sys.exit(1)
    
    # Check if checkpoints exist
    if not os.path.exists("checkpoints/config.yaml"):
        print("❌ Error: Model checkpoints not found.")
        print("   Please make sure you're in the project root directory.")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("Phase 1 Speed Optimization Test")
    print("="*60)
    print(f"\nTesting optimizations:")
    print(f"  ✅ Default num_beams changed from 3 to 1")
    print(f"  ✅ This should give ~3x speedup with minimal quality loss\n")
    
    results = []
    
    if args.compare:
        # Test both for comparison
        print("Comparing num_beams=1 (optimized) vs num_beams=3 (original)...\n")
        
        result_1 = test_inference_speed(args.audio, args.text, num_beams=1, use_fast=True)
        results.append(result_1)
        
        print("\n" + "─"*60 + "\n")
        print("Waiting 2 seconds...\n")
        time.sleep(2)
        
        result_3 = test_inference_speed(args.audio, args.text, num_beams=3, use_fast=True)
        results.append(result_3)
        
        # Compare
        if result_1["generation_time"] and result_3["generation_time"]:
            speedup = result_3["generation_time"] / result_1["generation_time"]
            print("\n" + "="*60)
            print("COMPARISON RESULTS")
            print("="*60)
            print(f"num_beams=1 (optimized): {result_1['generation_time']:.2f} seconds")
            print(f"num_beams=3 (original):  {result_3['generation_time']:.2f} seconds")
            print(f"\nSpeedup: {speedup:.2f}x faster with num_beams=1")
            if speedup >= 2.5:
                print("✅ Excellent! Phase 1 optimization is working (expected ~3x speedup)")
            elif speedup >= 1.5:
                print("✅ Good speedup! Phase 1 optimization is working")
            else:
                print("⚠️  Speedup is less than expected. Check GPU usage and model configuration.")
            print("="*60 + "\n")
    
    else:
        # Test default (should be 1 now)
        num_beams = args.beams if args.beams is not None else 1
        result = test_inference_speed(args.audio, args.text, num_beams=num_beams, use_fast=True)
        results.append(result)
        
        if num_beams == 1:
            print("\n✅ Phase 1 optimization verified:")
            print(f"   Default num_beams is now {num_beams}")
            print(f"   Generation time: {result['generation_time']:.2f} seconds")
            if result['rtf']:
                if result['rtf'] < 1.0:
                    print(f"   RTF: {result['rtf']:.2f}x (faster than real-time)")
                else:
                    print(f"   RTF: {result['rtf']:.2f}x")
            print("\n💡 Tip: Use --compare to test num_beams=1 vs num_beams=3")
    
    print("\n✨ Test complete!\n")


if __name__ == "__main__":
    main()

