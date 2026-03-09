#!/usr/bin/env python3
"""
Script to download a YouTube video and transcribe its audio to text using Whisper.
"""

import yt_dlp
import whisper
import os

def download_audio(url):
    """Download audio from YouTube URL."""
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'audio.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        ydl.download([url])
    # Find the downloaded file
    ext = info['ext']
    audio_file = f'audio.{ext}'
    return audio_file

def transcribe_audio(audio_file):
    """Transcribe audio to text using Whisper."""
    model = whisper.load_model("medium")  # Using medium model for better multilingual support
    result = model.transcribe(audio_file, language='bn')
    return result

def main():
    url = "https://www.youtube.com/watch?v=0WByFW1MvNc"

    print("Downloading audio...")
    audio_file = download_audio(url)

    print("Transcribing audio...")
    result = transcribe_audio(audio_file)

    print(f"Detected language: {result['language']}")
    print("Transcription:")
    print(result["text"])

    # Clean up
    if os.path.exists(audio_file):
        os.remove(audio_file)

if __name__ == "__main__":
    main()