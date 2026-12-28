
import torch
import torchaudio
import soundfile as sf


def preprocess_audio(file_path):

    # Load audio file
    audio, sample_rate = sf.read(
        file_path, dtype="float32", always_2d=True
    )

    # Convert NumPy array into PyTorch tensor
    waveform = torch.from_numpy(audio.T.copy())

    # Convert stereo to mono
    if waveform.shape[0] > 1:
        waveform = waveform.mean(dim=0, keepdim=True)

    # Resample audio to 16 kHz
    if sample_rate != 16000:
        resampler = torchaudio.transforms.Resample(
            orig_freq=sample_rate,
            new_freq=16000
        )

        waveform = resampler(waveform)

    return waveform
