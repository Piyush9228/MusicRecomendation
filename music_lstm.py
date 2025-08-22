import torch
import torch.nn as nn
import numpy as np

class MelodyLSTM(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(MelodyLSTM, self).__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out

def generate_notes(model, start_note=60, num_notes=16):
    notes = [start_note]
    note_tensor = torch.tensor([[ [start_note] ]], dtype=torch.float32)
    for _ in range(num_notes-1):
        pred = model(note_tensor).item()
        next_note = int(round(pred))
        notes.append(next_note)
        note_tensor = torch.tensor([[ [next_note] ]], dtype=torch.float32)
    return notes

if __name__ == "__main__":
    model = MelodyLSTM(1, 32, 1)
    notes = generate_notes(model)
    print(notes)
