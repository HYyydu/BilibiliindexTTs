"""
Example FastAPI server for iOS voice cloning integration with LLMs.

This is a simplified example - see IOS_DEPLOYMENT_GUIDE.md for full implementation.

Usage:
    pip install fastapi uvicorn python-multipart openai
    python api_server_example.py
"""

import os
import time
import base64
import asyncio
from typing import Optional
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI(
    title="IndexTTS Voice Cloning API",
    description="API for iOS voice cloning with LLM integration",
    version="1.0.0"
)

# CORS middleware for iOS app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production (e.g., ["https://your-ios-app.com"])
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global TTS model instance (loaded at startup)
tts_model = None

# Voice storage directory (use absolute paths based on script location)
SCRIPT_DIR = Path(__file__).parent.absolute()
VOICE_DIR = SCRIPT_DIR / "voices"
OUTPUT_DIR = SCRIPT_DIR / "outputs"
VOICE_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)


# Request/Response models
class ChatRequest(BaseModel):
    user_message: str
    user_id: str
    llm_provider: str = "openai"
    model: str = "gpt-3.5-turbo"  # Use gpt-3.5-turbo for cost, gpt-4 for quality


class ChatResponse(BaseModel):
    text: str
    audio_base64: str
    sample_rate: int


class VoiceRegistrationResponse(BaseModel):
    user_id: str
    voice_registered: bool
    message: str


@app.on_event("startup")
async def load_model():
    """Load IndexTTS model at server startup."""
    global tts_model
    try:
        print("Loading IndexTTS model...")
        from indextts.infer_v2 import IndexTTS2
        
        # Check if CPU mode is forced via environment variable
        force_cpu = os.getenv("FORCE_CPU", "false").lower() == "true"
        device = "cpu" if force_cpu else None
        
        if force_cpu:
            print("⚠️  CPU mode forced via FORCE_CPU environment variable")
        
        # PHASE 1 OPTIMIZATION: Optimized configuration for real-time use
        # - use_fp16=True: 2x speedup on modern GPUs (requires Tensor Cores)
        # - use_accel=True: 20-50% speedup with Flash Attention
        # - use_cuda_kernel=True: 10-30% speedup for BigVGAN vocoder
        # - num_beams=1: 3x speedup (changed from default 3 to 1)
        tts_model = IndexTTS2(
            cfg_path="checkpoints/config.yaml",
            model_dir="checkpoints",
            device=device,  # Force CPU if FORCE_CPU=true, otherwise auto-detect
            use_fp16=True,  # Enable FP16 for ~2x speedup (auto-disabled on CPU/MPS)
            use_accel=True,  # Enable Flash Attention if available (~20-50% speedup)
            use_cuda_kernel=True,  # Enable CUDA kernels if available (~10-30% speedup)
        )
        print(f"✅ Model loaded successfully on device: {tts_model.device}!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        print("⚠️  Make sure you have downloaded the model checkpoints.")
        raise


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "online",
        "model_loaded": tts_model is not None,
        "endpoints": {
            "register_voice": "/api/voice/register",
            "generate_speech": "/api/tts/generate",
            "chat_with_voice": "/api/chat/voice",
        }
    }


@app.post("/api/voice/register", response_model=VoiceRegistrationResponse)
async def register_voice(
    user_id: str = Form(...),
    audio: UploadFile = File(...),
):
    """
    Register a user's voice for cloning.
    
    Args:
        user_id: Unique identifier for the user
        audio: Audio file (WAV format, 3-5 seconds recommended)
    
    Returns:
        Confirmation that voice was registered
    """
    if tts_model is None:
        raise HTTPException(status_code=503, detail="TTS model not loaded")
    
    # Validate audio file
    # Note: curl may not send content-type, so we check filename extension as fallback
    if audio.content_type and not audio.content_type.startswith("audio/"):
        # If content-type is set but not audio/, reject
        raise HTTPException(status_code=400, detail="Invalid audio file format")
    # If no content-type, check filename extension
    if not audio.content_type:
        filename = audio.filename or ""
        if not filename.lower().endswith(('.wav', '.mp3', '.m4a', '.flac', '.ogg')):
            raise HTTPException(status_code=400, detail="Invalid audio file format. Expected WAV, MP3, M4A, FLAC, or OGG")
    
    # Save audio file
    voice_path = VOICE_DIR / f"{user_id}_voice.wav"
    
    try:
        audio_bytes = await audio.read()
        with open(voice_path, "wb") as f:
            f.write(audio_bytes)
        
        # Verify file can be loaded (basic validation)
        import torchaudio
        try:
            audio_tensor, sr = torchaudio.load(str(voice_path))
            duration = audio_tensor.shape[-1] / sr
            if duration < 1.0:
                raise HTTPException(
                    status_code=400,
                    detail=f"Audio too short ({duration:.1f}s). Need at least 1 second."
                )
            if duration > 15.0:
                print(f"⚠️  Audio is long ({duration:.1f}s). Recommend 3-5 seconds.")
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Invalid audio file: {e}")
        
        return VoiceRegistrationResponse(
            user_id=user_id,
            voice_registered=True,
            message=f"Voice registered successfully ({duration:.1f} seconds)"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error registering voice: {e}")


@app.post("/api/tts/generate")
async def generate_speech(
    text: str = Form(...),
    user_id: str = Form(...),
):
    """
    Generate speech from text using cloned voice.
    
    Args:
        text: Text to synthesize
        user_id: User ID to get voice profile
    
    Returns:
        Base64-encoded audio file
    """
    if tts_model is None:
        raise HTTPException(status_code=503, detail="TTS model not loaded")
    
    # Get user's voice file
    voice_path = VOICE_DIR / f"{user_id}_voice.wav"
    
    if not voice_path.exists():
        raise HTTPException(status_code=404, detail="Voice not registered. Please register voice first.")
    
    if not text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        # Generate speech with optimized settings for real-time
        output_path = OUTPUT_DIR / f"{user_id}_{int(time.time())}.wav"
        
        # Optimized generation settings for speed
        # infer_generator is a generator, so we need to consume it to execute
        generator = tts_model.infer_generator(
            spk_audio_prompt=str(voice_path),
            text=text,
            output_path=str(output_path),
            max_text_tokens_per_segment=80,  # Shorter segments for lower latency
            num_beams=1,  # Greedy decoding for speed (3x faster)
            max_mel_tokens=400,  # Reduce for faster generation
            temperature=0.8,
            top_p=0.8,
            top_k=30,
        )
        # Consume the generator to actually generate the audio
        try:
            import traceback
            result = list(generator)
            print(f"Generator completed, result: {result}")
        except Exception as gen_error:
            error_traceback = traceback.format_exc()
            print(f"TTS Generation Error:\n{error_traceback}")
            raise HTTPException(status_code=500, detail=f"Error during TTS generation: {str(gen_error)}\nTraceback: {error_traceback}")
        
        # Verify file was created
        if not output_path.exists():
            raise HTTPException(status_code=500, detail=f"Audio file was not created at {output_path}")
        
        # Read generated audio and encode as base64
        with open(output_path, "rb") as f:
            audio_data = f.read()
        
        audio_base64 = base64.b64encode(audio_data).decode()
        
        # Get audio duration
        import torchaudio
        audio_tensor, sr = torchaudio.load(str(output_path))
        duration = audio_tensor.shape[-1] / sr
        
        # Clean up temporary file (optional - keep for debugging)
        # output_path.unlink()
        
        return {
            "audio_base64": audio_base64,
            "sample_rate": 22050,
            "duration": duration,
            "text_length": len(text)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating speech: {e}")


@app.post("/api/chat/voice", response_model=ChatResponse)
async def chat_with_voice(request: ChatRequest):
    """
    Complete chat flow: LLM → TTS → Audio response.
    
    This endpoint:
    1. Sends user message to LLM (OpenAI, etc.)
    2. Gets LLM response text
    3. Generates speech from LLM response using cloned voice
    4. Returns both text and audio
    """
    import traceback
    try:
        print(f"\n=== Chat Voice Request ===")
        print(f"User ID: {request.user_id}")
        print(f"Message: {request.user_message[:50]}...")
        print(f"Provider: {request.llm_provider}, Model: {request.model}")
        
        if tts_model is None:
            raise HTTPException(status_code=503, detail="TTS model not loaded")
        
        # Verify voice is registered
        voice_path = VOICE_DIR / f"{request.user_id}_voice.wav"
        print(f"Checking voice path: {voice_path}")
        if not voice_path.exists():
            raise HTTPException(status_code=404, detail="Voice not registered. Please register voice first.")
        print(f"Voice file found: {voice_path}")
        
    except HTTPException:
        raise
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"Error in initial checks:\n{error_traceback}")
        raise HTTPException(status_code=500, detail=f"Error in initial setup: {e}\nTraceback: {error_traceback}")
    
    try:
        # Step 1: Get LLM response
        llm_response = await get_llm_response(
            user_message=request.user_message,
            provider=request.llm_provider,
            model=request.model,
            user_id=request.user_id
        )
        
        # Step 2: Generate speech from LLM response
        output_path = OUTPUT_DIR / f"{request.user_id}_{int(time.time())}.wav"
        
        # infer_generator is a generator, so we need to consume it to execute
        generator = tts_model.infer_generator(
            spk_audio_prompt=str(voice_path),
            text=llm_response,
            output_path=str(output_path),
            max_text_tokens_per_segment=80,
            num_beams=1,  # Greedy decoding for speed
            max_mel_tokens=400,
            temperature=0.8,
            top_p=0.8,
            top_k=30,
        )
        # Consume the generator to actually generate the audio
        try:
            import traceback
            result = list(generator)
            print(f"Generator completed, result: {result}")
        except Exception as gen_error:
            error_traceback = traceback.format_exc()
            print(f"TTS Generation Error:\n{error_traceback}")
            raise HTTPException(status_code=500, detail=f"Error during TTS generation: {str(gen_error)}\nTraceback: {error_traceback}")
        
        # Verify file was created
        if not output_path.exists():
            raise HTTPException(status_code=500, detail=f"Audio file was not created at {output_path}")
        
        # Read audio and encode
        with open(output_path, "rb") as f:
            audio_data = f.read()
        
        audio_base64 = base64.b64encode(audio_data).decode()
        
        return ChatResponse(
            text=llm_response,
            audio_base64=audio_base64,
            sample_rate=22050
        )
    except HTTPException:
        raise
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"\n❌ ERROR in chat flow:\n{error_traceback}")
        raise HTTPException(status_code=500, detail=f"Error in chat flow: {str(e)}\n\nFull traceback:\n{error_traceback}")


async def get_llm_response(
    user_message: str,
    provider: str,
    model: str,
    user_id: str
) -> str:
    """
    Get response from LLM provider.
    
    Supports OpenAI by default. Can be extended for other providers.
    """
    if provider == "openai":
        try:
            import sys
            import traceback
            print(f"Python executable: {sys.executable}")
            print(f"Python version: {sys.version}")
            
            try:
                import openai
                print(f"OpenAI imported successfully, version: {openai.__version__}")
            except ImportError as import_err:
                error_traceback = traceback.format_exc()
                print(f"Failed to import openai:\n{error_traceback}")
                raise HTTPException(
                    status_code=500,
                    detail=f"OpenAI library not installed. Install with: pip install openai\nPython: {sys.executable}\nError: {import_err}"
                )
            
            # Check if API key is set
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise HTTPException(
                    status_code=500,
                    detail="OPENAI_API_KEY not set. Please set it as an environment variable."
                )
            
            # Support both old and new OpenAI API
            try:
                # Try new API (v1.0+)
                from openai import OpenAI
                client = OpenAI(api_key=api_key)
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful assistant. Keep responses concise and conversational."
                        },
                        {
                            "role": "user",
                            "content": user_message
                        }
                    ],
                    max_tokens=500,  # Limit response length for faster TTS
                    temperature=0.7,
                )
                return response.choices[0].message.content.strip()
            except (ImportError, AttributeError) as api_err:
                # Fall back to old API (v0.x)
                print(f"New API failed, trying old API. Error: {api_err}")
                openai.api_key = api_key
                response = openai.ChatCompletion.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful assistant. Keep responses concise and conversational."
                        },
                        {
                            "role": "user",
                            "content": user_message
                        }
                    ],
                    max_tokens=500,  # Limit response length for faster TTS
                    temperature=0.7,
                )
                return response.choices[0].message.content.strip()
        except HTTPException:
            raise
        except Exception as e:
            error_traceback = traceback.format_exc()
            print(f"LLM API error:\n{error_traceback}")
            raise HTTPException(status_code=500, detail=f"LLM API error: {e}\nTraceback: {error_traceback}")
    else:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported LLM provider: {provider}. Currently supports: openai"
        )


@app.get("/api/health")
async def health_check():
    """Detailed health check."""
    model_status = {
        "loaded": tts_model is not None,
        "device": str(tts_model.device) if tts_model else None,
    }
    
    return {
        "status": "healthy" if tts_model else "degraded",
        "model": model_status,
        "voice_directory": str(VOICE_DIR),
        "output_directory": str(OUTPUT_DIR),
    }


if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting IndexTTS Voice Cloning API Server...")
    print("📖 See IOS_DEPLOYMENT_GUIDE.md for iOS integration examples")
    print("")
    print("⚠️  Make sure to:")
    print("   1. Set OPENAI_API_KEY environment variable (for LLM integration)")
    print("   2. Have model checkpoints in ./checkpoints/ directory")
    print("   3. Install dependencies: pip install fastapi uvicorn python-multipart openai")
    print("")
    print("💡 Performance Tips:")
    print("   - Set FORCE_CPU=true to test CPU mode (may help on Apple Silicon)")
    print("   - For best performance, use NVIDIA GPU with CUDA")
    print("")
    
    uvicorn.run(
        app,
        host="0.0.0.0",  # Allow external connections (change to 127.0.0.1 for local only)
        port=8000,
        log_level="info"
    )

