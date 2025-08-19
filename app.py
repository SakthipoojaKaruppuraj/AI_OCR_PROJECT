from flask import Flask, render_template, request, jsonify
import pytesseract
from PIL import Image
import cv2
import os

app = Flask(__name__)

# Configure the path for tesseract (if necessary)
# Uncomment the line below if Tesseract is not in your PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Folder to store uploaded files
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Function to extract text from image
def extract_text_from_image(image_path):
    img = cv2.imread(image_path)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh_img = cv2.threshold(gray_img, 150, 255, cv2.THRESH_BINARY)
    text = pytesseract.image_to_string(thresh_img, config='--psm 6')
    return text

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400  # 400 Bad Request
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    try:
        # Save the uploaded file
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Extract text from the uploaded image
        text = extract_text_from_image(filepath)
        
        # Return the recognized text as JSON
        return jsonify({"text": text})
    
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500  # 500 Internal Server Error

if __name__ == '__main__':
    app.run(debug=True)
