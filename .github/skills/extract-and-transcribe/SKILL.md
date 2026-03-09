---
name: extract-and-transcribe
description: "Use when: extracting text from documents (PDF/DOCX), processing Bangla audio transcriptions, or downloading and transcribing YouTube videos. Provides quick checklist for setup validation, script selection, and output quality checks."
---

# Extract and Transcribe Skill

Package for processing documents, audio files, and YouTube transcriptions with text extraction and Bangla audio transcription capabilities.

## Workflow Overview

This skill guides you through three main extraction paths:
- **Document Parsing** → Convert documents (PDF, DOCX, etc.) to Markdown text
- **Audio Transcription** → Extract audio and transcribe to Bangla text  
- **YouTube Transcription** → Download YouTube audio and transcribe to Bangla text

## Pre-Processing Checklist

Before running any script, verify:

- [ ] **Dependencies installed**: Docling, Whisper, FFmpeg, yt-dlp, torch
  ```powershell
  pip install docling whisper ffmpeg yt-dlp torch
  ```
- [ ] **GPU available** (optional but recommended for Whisper):
  ```powershell
  python -c "import torch; print(f'GPU Available: {torch.cuda.is_available()}')"
  ```
- [ ] **FFmpeg installed** (required for audio extraction):
  ```powershell
  ffmpeg -version
  ```
- [ ] **Input file exists and correct format**
  - Documents: PDF, DOCX, PPTX, etc.
  - Audio: WebM, MP3, WAV, etc.
  - URL: Valid YouTube URL

## Decision Flow: Choose Your Path

### Path 1: Document Parsing
**When**: You have a document file (PDF, DOCX, etc.)

1. Verify input document exists: `ls your_document.*`
2. Run: `python docling_script.py your_document.pdf`
3. Output saved to: `output.md`
4. ✓ Validate: Check `output.md` contains extracted text

### Path 2: Audio Transcription  
**When**: You have a WebM or audio file to transcribe to Bangla

1. Verify audio file exists: `ls your_audio.webm`
2. Update `webm_file` path in `extract_bangla_audio.py`
3. Run: `python extract_bangla_audio.py`
4. Steps executed:
   - Audio extracted to WAV format
   - Whisper loads medium model (GPU if available)
   - Transcription output saved
5. ✓ Validate: Check `bangla_audio.txt` for transcription text

### Path 3: YouTube Transcription
**When**: You have a YouTube video URL to transcribe to Bangla

1. Update `url` variable in `youtube_transcript.py`
2. Run: `python youtube_transcript.py`
3. Steps executed:
   - Audio downloaded from YouTube
   - Whisper transcribes to Bangla
   - Detected language printed
   - Audio file auto-cleaned up
4. ✓ Validate: Check console output for transcription text

## Quality Checks

After running any script:

- [ ] **No errors in output**: Check stderr for exceptions
- [ ] **File size reasonable**: Output shouldn't be empty
  ```powershell
  ls -l output.md, *.txt, *.wav
  ```
- [ ] **Bangla transcriptions**: Verify output contains Bangla characters
- [ ] **GPU was used** (if available): Check console for `GPU Available: [device_name]`

## Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Run: `pip install docling whisper torch` |
| FFmpeg not found | Install FFmpeg or add to PATH |
| GPU not detected | Reinstall torch with CUDA support |
| Empty output | Check input file format and encoding |
| Bangla text mojibake | Use UTF-8 encoding in text editor |

## Output Files

| Script | Output File | Format |
|--------|------------|--------|
| `docling_script.py` | `output.md` | Markdown |
| `extract_bangla_audio.py` | `transcription_bangla.txt` | UTF-8 Text |
| `youtube_transcript.py` | Console output | Bangla text |

## Tips

- **Batch processing**: Modify scripts to accept command-line arguments for automation
- **Database storage**: Save outputs to a database instead of files for scalability
- **Voice quality**: Use "medium" model; "large" model for higher accuracy (slower)
- **Storage**: Keep extracted audio files in `document/` folder to organize outputs

---

**Related workflows**: document-analysis, audio-processing, language-detection
