from src.preprocessing import preprocess_audio

waveform = preprocess_audio("samples/test.wav")

print("Audio processed successfully!")
print("Waveform shape:", waveform.shape)
print("Sampling rate: 16000 Hz")
print("Duration:", waveform.shape[-1] / 16000, "seconds")