
import subprocess


def record_audio(file_path, duration=5):

    print("Recording... Speak now!", flush=True)

    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel", "error",
            "-y",
            "-f", "pulse",
            "-i", "default",
            "-t", str(duration),
            "-ar", "16000",
            "-ac", "1",
            "-c:a", "pcm_s16le",
            str(file_path)
        ],
        check=True
    )

    print("Recording completed!")

    return file_path
