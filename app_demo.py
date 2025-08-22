import argparse
import json
import torch
from emotion_infer import detect_emotion
import midi_utils
import os
from music_lstm import MelodyLSTM, generate_notes
from midi_utils import notes_to_midi

parser = argparse.ArgumentParser()
parser.add_argument("--text", type=str, required=True, help="Input text for mood detection")
args = parser.parse_args()

# Load config
with open("config.json") as f:
    mood_map = json.load(f)

# Detect emotion
emotion = detect_emotion(args.text)
print(f"Detected emotion: {emotion}")

# Map to music params
params = mood_map.get(emotion, mood_map["calm"])

# Load / init model
model = MelodyLSTM(1, 32, 1)
# Generate notes
notes = generate_notes(model, start_note=60, num_notes=16)

# Save MIDI
output_path = "outputs/generated.mid"
notes_to_midi(notes, tempo=params["tempo"], instrument=params["instrument"], output_path=output_path)
print(f"Music generated: {output_path}")
