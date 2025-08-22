import pretty_midi

def notes_to_midi(notes, tempo=120, instrument=0, output_path="output.mid"):
    midi_obj = pretty_midi.PrettyMIDI()
    program = instrument
    inst = pretty_midi.Instrument(program=program)
    time = 0
    for note in notes:
        pitch = note
        start = time
        end = time + 0.5
        note_obj = pretty_midi.Note(
            velocity=100, pitch=pitch, start=start, end=end
        )
        inst.notes.append(note_obj)
        time += 0.5
    midi_obj.instruments.append(inst)
    midi_obj.write(output_path)
