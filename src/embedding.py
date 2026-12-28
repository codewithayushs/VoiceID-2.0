
import torch
import torch.nn.functional as F

from speechbrain.inference.speaker import EncoderClassifier
from speechbrain.utils.fetching import LocalStrategy
from src.preprocessing import preprocess_audio


# Load pretrained model
model = EncoderClassifier.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb",
    savedir="models/ecapa",
    run_opts={"device": "cpu"},
    local_strategy=LocalStrategy.COPY
)


def extract_embedding(file_path):

    # Preprocess audio
    waveform = preprocess_audio(file_path)

    # Extract speaker embedding
    with torch.inference_mode():
        embedding = model.encode_batch(waveform)

    # Convert to one-dimensional vector
    embedding = embedding.flatten()

    # Normalize embedding
    embedding = F.normalize(embedding, p=2, dim=0)

    return embedding
