import fluidsynth
import os

import pretty_midi

def save_midi_and_wav(output_notes, tempo, filename="outputs/generated.mid"):
    midi_stream = pretty_midi.PrettyMIDI()
    piano = pretty_midi.Instrument(program=0)

    time = 0
    for note in output_notes:
        midi_note = pretty_midi.Note(
            velocity=100, pitch=pretty_midi.note_name_to_number(note),
            start=time, end=time+0.5
        )
        piano.notes.append(midi_note)
        time += 0.5

    midi_stream.instruments.append(piano)

    # Save MIDI
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    midi_stream.write(filename)

    # Convert MIDI to WAV
    sf2_path = "soundfonts/FluidR3_GM.sf2"  # path to your soundfont
    wav_filename = filename.replace(".mid", ".wav")

    fs = fluidsynth.Synth()
    fs.start(driver="dsound")  # DirectSound for Windows
    fs.sfload(sf2_path)
    fs.program_select(0, 0, 0, 0)  # piano
    fs.midi_file_player(filename)
    audio_data = fs.get_samples(44100)
    fs.delete()

    # Save WAV
    import soundfile as sf
    sf.write(wav_filename, audio_data, 44100, format='WAV')
    print(f"MIDI saved to {filename}")
    print(f"WAV saved to {wav_filename}")
