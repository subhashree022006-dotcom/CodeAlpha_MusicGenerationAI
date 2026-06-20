# CodeAlpha_MusicGenerationAI
## About
An AI Music Generator built with Python and music21 
library that generates unique music based on 
different moods using artificial intelligence.

## Features
- Generate music based on 4 moods
- Happy, Sad, Energetic and Calm
- Adjustable number of notes
- Download generated music as MIDI file
- Different musical scales per mood
- Beautiful dark themed UI

## Technologies Used
- Python
- Flask
- Music21 Library
- AI Music Generation
- HTML, CSS, JavaScript

## How to Run
1. Clone the repository
2. Install requirements:
   pip install flask music21 numpy
3. Run: python app.py
4. Open: http://127.0.0.1:5000

## Project Structure
- app.py - Flask backend
- music_generator.py - AI music generation engine
- templates/index.html - Main interface
- static/style.css - Styling
- static/generated/ - Generated MIDI files

## Moods and Music Theory
- Happy - C Major scale at 140 BPM
- Sad - A Minor scale at 70 BPM
- Energetic - G Major scale at 180 BPM
- Calm - D Major scale at 80 BPM
