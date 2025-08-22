# Micro-Mood Based Music Generator

This project detects **micro-moods** from text and generates a matching short melody using an **LSTM model**.

## Features
- Text-based emotion detection (BERT or fallback model)
- Mood → music parameter mapping (tempo, scale, instrument)
- LSTM-based melody generator
- Output saved as MIDI

## Quick Start
```bash
cd micro_mood_music
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run the demo
python app_demo.py --text "i feel calm but a little sad about today"
```
