from speechbrain.inference.speaker import EncoderClassifier
from speechbrain.utils.fetching import LocalStrategy

print("Loading ECAPA-TDNN model...")

model = EncoderClassifier.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb",
    savedir="models/ecapa",
    run_opts={"device": "cpu"},
    local_strategy=LocalStrategy.COPY
)

print("Model loaded successfully!")