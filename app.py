from flask import Flask, render_template, request, jsonify, send_file
from music_generator import generator
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        mood = data.get('mood', 'happy')
        num_notes = int(data.get('num_notes', 32))
        
        # Generate music
        score = generator.generate_melody(
            mood=mood,
            num_notes=num_notes
        )
        
        # Save as MIDI
        filename = f'music_{mood}.mid'
        filepath = generator.save_midi(score, filename)
        
        return jsonify({
            'status': 'success',
            'file': f'/download/{filename}',
            'mood': mood,
            'notes': num_notes
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download(filename):
    filepath = os.path.join('static/generated', filename)
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)