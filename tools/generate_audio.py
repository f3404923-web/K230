#!/usr/bin/env python3
"""Generate alert WAV file for K230 voice alert.

Usage: python generate_audio.py --text "???????" --output alert.wav

Supports Chinese TTS via edge-tts (recommended) or simple sine wave generation.
"""
import argparse
import struct
import math
import wave

def generate_tone_wav(output, freq=880, duration=0.5, sample_rate=16000, volume=0.5):
    """Generate a simple sine wave WAV file as fallback."""
    n_samples = int(sample_rate * duration)
    with wave.open(output, "w") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        for i in range(n_samples):
            t = i / sample_rate
            # Dual tone: alternating A5 + C6
            tone = math.sin(2 * math.pi * freq * t)
            if i % int(sample_rate * 0.3) < int(sample_rate * 0.15):
                tone = 0  # gap between beeps
            sample = int(tone * volume * 32767)
            wav.writeframes(struct.pack("<h", sample))
    print(f"[OK] Generated tone WAV: {output}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="alert.wav", help="Output WAV path")
    parser.add_argument("--freq", type=int, default=880, help="Tone frequency")
    parser.add_argument("--duration", type=float, default=0.5, help="Duration (seconds)")
    args = parser.parse_args()

    # Try edge-tts for Chinese TTS
    try:
        import edge_tts
        import asyncio
        text = "???????????????"
        asyncio.run(edge_tts.generate_audio(text, args.output))
        print(f"[OK] Generated TTS WAV: {args.output}")
    except ImportError:
        print("[WARN] edge-tts not installed, generating tone instead")
        print("  Install: pip install edge-tts")
        generate_tone_wav(args.output, args.freq, args.duration)

if __name__ == "__main__":
    main()
