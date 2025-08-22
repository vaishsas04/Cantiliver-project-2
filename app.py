from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
from ocr_engine import extract_text  

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = 'static/uploads'

@app.route('/', methods=['GET', 'POST'])
def index():
    extracted_text = ''  
    image_url = ''      

    if request.method == 'POST':
        image = request.files.get('image')  
        if image and image.filename:  
            filename = secure_filename(image.filename)
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            image.save(image_path)

            extracted_text = extract_text(image_path)

            image_url = f"/{image_path}"

    return render_template('index.html', text=extracted_text, image=image_url)

if __name__ == '__main__':
    app.run(debug=True)
