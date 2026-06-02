# Audio Transcriber

Transcribes audio files using OpenAI Whisper.

## Setup

```
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your OpenAI API key.

## Usage

Transcribe a single file:
```
python transcribe.py interview.mp3
```

Transcribe a single file with a specific language:
```
python transcribe.py interview.mp3 bg
```

Transcribe all audio files in a directory:
```
python transcribe.py ./audio_files bg
```

Output is saved as a `.txt` file next to the source audio file.

## Supported formats

mp3, mp4, mpeg, mpga, m4a, wav, webm
