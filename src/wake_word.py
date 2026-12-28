import subprocess
import numpy as np
import soundfile as sf

from collections import deque
from pathlib import Path
from tempfile import TemporaryDirectory

from openwakeword.model import Model
from src.recognition import recognize_speaker

model = Model(
    wakeword_models=["hey_jarvis"],
    inference_framework="onnx"
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 1280

WAKE_THRESHOLD = 0.30
SPEAKER_THRESHOLD = 0.50
OWNER_NAME = "Ayush"

BUFFER_SECONDS = 3


def wait_for_wake_word(registry):

    if OWNER_NAME not in registry.profiles:
        raise ValueError("Owner profile not registered")

    model.reset()

    audio_buffer = deque(
        maxlen=int(
            SAMPLE_RATE * BUFFER_SECONDS / CHUNK_SIZE
        )
    )

    print("\nWaiting for owner's wake word...")

    stream = subprocess.Popen(
        [
            "parec",
            "--raw",
            "--format=s16le",
            "--rate=16000",
            "--channels=1",
            "--latency-msec=80"
        ],
        stdout=subprocess.PIPE
    )

    try:

        while True:

            data = stream.stdout.read(CHUNK_SIZE * 2)

            if len(data) != CHUNK_SIZE * 2:
                raise RuntimeError("Audio stream interrupted")

            audio = np.frombuffer(
                data,
                dtype=np.int16
            )

            audio_buffer.append(audio.copy())

            predictions = model.predict(audio)

            for name, score in predictions.items():

                if score < WAKE_THRESHOLD:
                    continue

                print("\nWake word detected!")

                wake_audio = np.concatenate(
                    list(audio_buffer)
                )

                try:
                    with TemporaryDirectory() as folder:

                        audio_file = str(
                            Path(folder) / "wake.wav"
                        )

                        sf.write(
                            audio_file,
                            wake_audio,
                            SAMPLE_RATE
                        )

                        profile, similarity = recognize_speaker(
                            registry,
                            audio_file,
                            threshold=SPEAKER_THRESHOLD
                        )

                    print("Speaker:", profile)
                    print("Similarity:", similarity)

                    if profile == OWNER_NAME:

                        print("Owner verified!")
                        return True

                    print("Unknown speaker ignored.")

                except Exception as error:
                    print("Verification failed:", error)

                model.reset()
                audio_buffer.clear()
                break

    finally:

        if stream.poll() is None:

            stream.terminate()

            try:
                stream.wait(timeout=3)

            except subprocess.TimeoutExpired:
                stream.kill()
                stream.wait()

        stream.stdout.close()

        print("Standby microphone stopped.")