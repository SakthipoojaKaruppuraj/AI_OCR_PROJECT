import cv2
import pytesseract
from PIL import Image

# Configure path to tesseract executable (if not in your PATH)
# Uncomment the following line and set the correct path to tesseract if necessary
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(image_path):
    # Read image using OpenCV
    img = cv2.imread(image_path)
    
    # Convert image to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Optional: Apply thresholding to improve contrast
    _, thresh_img = cv2.threshold(gray_img, 150, 255, cv2.THRESH_BINARY)
    
    # Use Tesseract to extract text
    text = pytesseract.image_to_string(thresh_img, config='--psm 6')
    
    return text

# Example usage
image_path = 'handwritten_image.png'  # Path to the image containing handwritten text
recognized_text = extract_text_from_image(image_path)

print("Recognized Text:", recognized_text)
