cat > README.md <<'EOF'
# VoiceID 2.0

A personalized AI voice assistant with speaker verification
and wake-word detection, developed using Python.

## Overview

VoiceID combines speech recognition, speaker verification,
intent detection and system automation to provide a
personalized voice-controlled assistant.

## Features

- Wake-word detection using openWakeWord
- Speaker verification using ECAPA-TDNN
- Speaker comparison using cosine similarity
- Speech recognition using Faster Whisper
- Encrypted speaker embeddings
- SQLite-based user preferences
- Intent detection and command execution
- Text-to-speech integration
- Linux system automation
- FastAPI backend

## Architecture

```mermaid
flowchart TD
    A[Microphone] --> B[Wake Word Detection]
    B --> C[Speaker Verification]
    C --> D{Authorized Speaker?}
    D -->|Yes| E[Speech to Text]
    D -->|No| F[Reject Command]
    E --> G[Intent Detection]
    G --> H[Command Execution]
    H --> I[Text to Speech]
```

## Tech Stack

- Python
- PyTorch
- SpeechBrain
- Faster Whisper
- openWakeWord
- FastAPI
- SQLite
- NumPy
- Cryptography

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The application requires local model setup, environment
configuration, microphone access and speaker enrollment.

The dependency file records the development environment.
Additional platform-specific setup may be required.

## Project Status

Working Linux-based prototype under active development.

## Privacy and Limitations

Private audio recordings, speaker embeddings, encryption
keys, databases and downloaded model weights are excluded
from this repository.

Speaker verification is probabilistic and is not intended
as a production-grade authentication mechanism.

## Future Improvements

- Multi-user support
- Improved speaker verification accuracy
- Noise robustness
- Improved automated testing
- Dedicated hardware integration

## Author

Ayush Shenwar
EOF