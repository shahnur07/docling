#!/usr/bin/env python3
"""
Script to extract audio from WebM file and transcribe to Bangla text.
"""

import whisper
import os
import subprocess
import torch

def extract_webm_audio(webm_file, output_audio='extracted_audio.wav'):
    """Extract audio from WebM file using FFmpeg."""
    try:
        cmd = [
            'ffmpeg',
            '-i', webm_file,
            '-q:a', '0',
            '-map', 'a',
            output_audio,
            '-y'  # Overwrite output file if exists
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"Audio extracted successfully to {output_audio}")
        return output_audio
    except subprocess.CalledProcessError as e:
        print(f"Error extracting audio: {e}")
        return None

def transcribe_audio_bangla(audio_file):
    """Transcribe audio to Bangla text using Whisper with GPU."""
    # Check GPU availability
    if torch.cuda.is_available():
        device = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
        print(f"GPU Available: {gpu_name}")
    else:
        device = "cpu"
        print("GPU not available, using CPU")
    
    print("Loading Whisper medium model...")
    model = whisper.load_model("medium", device=device)
    
    print(f"Transcribing {audio_file} in Bangla using {device.upper()}...")
    result = model.transcribe(audio_file, language='bn')
    return result

def main():
    webm_file = "audio.webm"
    extracted_audio = "bangla_audio.wav"
    
    if not os.path.exists(webm_file):
        print(f"Error: {webm_file} not found!")
        return
    
    print(f"Extracting audio from {webm_file}...")
    audio_file = extract_webm_audio(webm_file, extracted_audio)
    
    if audio_file is None:
        print("Failed to extract audio")
        return
    
    print("\nStarting transcription...")
    result = transcribe_audio_bangla(audio_file)
    
    print(f"\nDetected language: {result['language']}")
    print("\nBangla Transcription:")
    print(result["text"])
    
    # Save transcription to file
    output_file = "transcription_bangla.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"Language: {result['language']}\n")
        f.write(f"Transcription:\n\n{result['text']}")
    print(f"\nTranscription saved to {output_file}")
    
    # Extracted audio file is saved
    print(f"\nExtracted audio saved to: {extracted_audio}")
    print(f"Transcription saved to: {output_file}")

if __name__ == "__main__":
    main()