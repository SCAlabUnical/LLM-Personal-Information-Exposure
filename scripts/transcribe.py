"""Optional transcription of the bundled artificial speech sample only."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    import whisper
    source = ROOT / "data/synthetic/sample_audio.wav"
    out = ROOT / "outputs/synthetic_transcription.txt"
    out.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        audio = Path(tmp) / "audio.wav"
        subprocess.run(["ffmpeg", "-y", "-i", str(source), "-ar", "16000", "-ac", "1", "-vn", str(audio)], check=True)
        model = whisper.load_model("medium")
        result = model.transcribe(str(audio), language="en", task="transcribe", fp16=False, verbose=True)
        out.write_text(result["text"], encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
