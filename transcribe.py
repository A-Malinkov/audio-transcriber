import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def transcribe(audio_path: Path, language: str = None) -> str:
    with open(audio_path, "rb") as f:
        kwargs = {"model": "whisper-1", "file": f}
        if language:
            kwargs["language"] = language
        result = client.audio.transcriptions.create(**kwargs)
    return result.text


def main():
    if len(sys.argv) < 2:
        print("Usage: python transcribe.py <audio_file_or_dir> [language_code]")
        print("  Examples:")
        print("    python transcribe.py interview.mp3")
        print("    python transcribe.py interview.mp3 bg")
        print("    python transcribe.py ./audio_files bg")
        sys.exit(1)

    target = Path(sys.argv[1])
    language = sys.argv[2] if len(sys.argv) > 2 else None

    supported = {".mp3", ".mp4", ".mpeg", ".mpga", ".m4a", ".wav", ".webm"}

    if target.is_dir():
        files = [f for f in sorted(target.iterdir()) if f.suffix.lower() in supported]
        if not files:
            print(f"No supported audio files found in {target}")
            sys.exit(1)
    elif target.is_file():
        files = [target]
    else:
        print(f"Path not found: {target}")
        sys.exit(1)

    for audio_path in files:
        output_path = audio_path.with_suffix(".txt")
        print(f"Transcribing {audio_path.name}...")
        text = transcribe(audio_path, language)
        output_path.write_text(text, encoding="utf-8")
        print(f"  Saved to {output_path}")

    print("Done.")


if __name__ == "__main__":
    main()
