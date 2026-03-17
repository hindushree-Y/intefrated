# ==========================================
# backend.py (FINAL WORKING VERSION)
# ==========================================

from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
from PIL import Image

# 🔑 Your Groq API key
API_KEY = ""

client = Groq(api_key=API_KEY)

app = Flask(__name__)
CORS(app)

# 👉 If using Windows, uncomment and set path
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


@app.route("/")
def home():
    return jsonify({"message": "Groq Backend Running 🚀"})


@app.route("/medicine", methods=["POST"])
def get_medicine_info():

    medicine = None

    # =========================
    # ✅ IMAGE INPUT (FIRST PRIORITY)
    # =========================
    if 'image' in request.files:
        file = request.files['image']

        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        try:
            image = Image.open(file.stream)

            # 🔥 Improve OCR accuracy
            image = image.convert("L")

            extracted_text = pytesseract.image_to_string(image)

            print("\n🔍 OCR TEXT:\n", extracted_text)

            # 🔥 Clean text
            lines = extracted_text.split("\n")
            lines = [line.strip() for line in lines if len(line.strip()) > 2]

            if not lines:
                return jsonify({"error": "Could not read text from image"}), 400

            medicine = lines[0]

        except Exception as e:
            return jsonify({"error": "Image processing failed: " + str(e)}), 500

    # =========================
    # ✅ TEXT INPUT
    # =========================
    elif request.is_json:
        data = request.get_json()
        medicine = data.get("medicine")

    else:
        return jsonify({"error": "Invalid request"}), 400

    if not medicine:
        return jsonify({"error": "Medicine not found"}), 400

    # =========================
    # GROQ AI CALL
    # =========================
    prompt = f"""
    Give detailed medical information about {medicine}.

    Format:
    1. What it is
    2. Uses
    3. Who can use it
    4. Dosage
    5. Side effects
    6. Warnings

    Keep it simple (5-6 lines).
    """

    try:
        response = client.chat.completions.create(
            model="moonshotai/kimi-k2-instruct",
            messages=[
                {"role": "system", "content": "You are a professional medical assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        result = response.choices[0].message.content

        return jsonify({
            "medicine": medicine,
            "response": result
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)