from flask import Flask, render_template, request, send_from_directory, flash, redirect
from werkzeug.utils import secure_filename
from pathlib import Path
from filekit.image_utils import resize_image
import os

app = Flask(__name__)
app.secret_key = 'dev'
UPLOAD_FOLDER = 'samples/uploads'
OUTPUT_FOLDER = 'samples/outputs'

Path(UPLOAD_FOLDER).mkdir(exist_ok=True)
Path(OUTPUT_FOLDER).mkdir(exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        flash('No file selected')
        return redirect('/')
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected')
        return redirect('/')
    
    if file and file.filename.lower().split('.')[-1] in {'png','jpg','jpeg','gif','webp','bmp'}:
        filename = secure_filename(file.filename)
        input_path = Path(UPLOAD_FOLDER) / filename
        file.save(input_path)

        width = request.form.get('width', type=int) or 1200
        height = request.form.get('height', type=int)

        output_filename = f"resized_{filename}"
        output_path = Path(OUTPUT_FOLDER) / output_filename

        resize_image(input_path, output_path, width, height)

        return render_template('result.html',
                             resized=output_filename,
                             download_url=f"/download/{output_filename}")
    
    flash('Please upload an image')
    return redirect('/')

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(OUTPUT_FOLDER, filename, as_attachment=True)

@app.route('/outputs/<filename>')
def outputs(filename):
    return send_from_directory(OUTPUT_FOLDER, filename)

if __name__ == '__main__':
    print("Real-Time Image Resizer is LIVE!")
    print("Go to -> http://127.0.0.1:5000")
    app.run(debug=True)