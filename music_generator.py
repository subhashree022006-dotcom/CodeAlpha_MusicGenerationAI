import random
import os
from music21 import stream, note, chord, tempo, meter, instrument

class MusicGenerator:
    def __init__(self):
        # Define musical scales
        self.scales = {
            'C_major': ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
            'A_minor': ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
            'G_major': ['G', 'A', 'B', 'C', 'D', 'E', 'F#'],
            'D_major': ['D', 'E', 'F#', 'G', 'A', 'B', 'C#'],
        }
        
        self.moods = {
            'happy': {
                'scale': 'C_major',
                'tempo': 140,
                'octaves': [4, 5],
                'durations': [0.5, 0.5, 1.0]
            },
            'sad': {
                'scale': 'A_minor',
                'tempo': 70,
                'octaves': [3, 4],
                'durations': [1.0, 2.0, 0.5]
            },
            'energetic': {
                'scale': 'G_major',
                'tempo': 180,
                'octaves': [4, 5],
                'durations': [0.25, 0.5, 0.25]
            },
            'calm': {
                'scale': 'D_major',
                'tempo': 80,
                'octaves': [3, 4],
                'durations': [1.0, 2.0, 1.5]
            }
        }
    
    def generate_melody(self, mood='happy', num_notes=32):
        """Generate a melody based on mood"""
        mood_settings = self.moods.get(mood, self.moods['happy'])
        scale_notes = self.scales[mood_settings['scale']]
        
        # Create music stream
        score = stream.Score()
        part = stream.Part()
        part.append(instrument.Piano())
        part.append(meter.TimeSignature('4/4'))
        part.append(tempo.MetronomeMark(
            number=mood_settings['tempo']
        ))
        
        # Generate notes
        for i in range(num_notes):
            # Pick random note from scale
            note_name = random.choice(scale_notes)
            octave = random.choice(mood_settings['octaves'])
            duration = random.choice(mood_settings['durations'])
            
            # Create note
            n = note.Note(f"{note_name}{octave}")
            n.quarterLength = duration
            part.append(n)
        
        score.append(part)
        return score
    
    def save_midi(self, score, filename='generated_music.mid'):
        """Save music as MIDI file"""
        output_folder = 'static/generated'
        os.makedirs(output_folder, exist_ok=True)
        
        filepath = os.path.join(output_folder, filename)
        score.write('midi', fp=filepath)
        return filepath

# Initialize generator
generator = MusicGenerator()