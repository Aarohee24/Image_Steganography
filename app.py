from flask import Flask, render_template, request, send_file
import os
import cv2

from core.lsb_embed import embed_data
from core.lsb_extract import extract_data
from core.encrypt import encrypt_message
from core.decrypt import decrypt_message
from core.metrics import psnr

app = Flask(__name__)

# 🔐 Keys
AES_KEY = b'Sixteen byte key'
RANDOM_KEY = 1234

# 📁 Folder paths
UPLOAD_FOLDER = "static/uploads/"
ENCODED_FOLDER = "static/encoded/"

# ✅ SAFER folder handling (FIXED)
if not os.path.isdir(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

if not os.path.isdir(ENCODED_FOLDER):
    os.makedirs(ENCODED_FOLDER)


# 🏠 Home Page
@app.route('/')
def home():
    return render_template('index.html')


# 📄 Encode Page
@app.route('/encode_page')
def encode_page():
    return render_template('encode.html')


# 📄 Decode Page
@app.route('/decode_page')
def decode_page():
    return render_template('decode.html')


# 🔐 ENCODE ROUTE
@app.route('/encode', methods=['POST'])
def encode():
    file = request.files.get('image')
    message = request.form.get('message')

    if not file or not message:
        return "Missing image or message"

    try:
        # Save uploaded image
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        # Read original image
        original_img = cv2.imread(filepath)

        # Encrypt message
        encrypted_msg = "START_MSG:" + encrypt_message(message, AES_KEY)

        # Embed data
        encoded_img = embed_data(filepath, encrypted_msg, RANDOM_KEY)

        # Save encoded image
        output_path = os.path.join(ENCODED_FOLDER, "encoded_" + file.filename)
        cv2.imwrite(output_path, encoded_img)

        # 📊 Calculate PSNR
        psnr_value = psnr(original_img, encoded_img)
        print(f"[INFO] PSNR: {psnr_value:.2f} dB")

        return send_file(output_path, as_attachment=True)

    except Exception as e:
        return f"Error during encoding: {str(e)}"


# 🔍 DECODE ROUTE
@app.route('/decode', methods=['POST'])
def decode():
    file = request.files.get('image')

    if not file:
        return "No file uploaded"

    try:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        extracted_data = extract_data(filepath, RANDOM_KEY)

        # 🔥 STEP 1: Check marker
        if not extracted_data.startswith("START_MSG:"):
            return render_template('decode.html', message="No hidden message found")

        # 🔥 STEP 2: Remove marker
        clean_data = extracted_data.replace("START_MSG:", "", 1)

        # 🔥 STEP 3: Decrypt
        decrypted_message = decrypt_message(clean_data, AES_KEY)

        return render_template('decode.html', message=decrypted_message)

    except Exception as e:
        print("Error:", e)
        return render_template('decode.html', message="No hidden message found")
    
# 🚀 Run App
if __name__ == '__main__':
    app.run(debug=True)