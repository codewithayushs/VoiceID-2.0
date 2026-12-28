
from faster_whisper import WhisperModel
from pathlib import Path
from src.preprocessing import preprocess_audio

ROOT_DIR = Path(__file__).resolve().parent.parent

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8",
    download_root=str(ROOT_DIR / "models" / "whisper")
)


def transcribe_audio(file_path):

    waveform = preprocess_audio(file_path)

    audio = waveform.squeeze(0).cpu().numpy()

    segments, info = model.transcribe(
        audio,
        beam_size=5,
        vad_filter=True
    )

    text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    return {
        "text": text,
        "language": info.language,
        "language_probability": round(
            info.language_probability, 4
        )
    }
