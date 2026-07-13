from flask import Flask, render_template, request
import os
import tempfile

from parser import extract_text_from_pdf
from ats import calculate_ats_score
from gemini_service import analyze_resume

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:
        return {"error": "No file uploaded"}

    file = request.files["resume"]

    if file.filename == "":
        return {"error": "No file selected"}

    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    # Save temporarily

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:

        file.save(temp.name)

        pdf_path = temp.name

    try:

        # Extract text

        resume_text = extract_text_from_pdf(pdf_path)

        # ATS Score

        ats_result = calculate_ats_score(resume_text)

        # Gemini Analysis

        ai_result = analyze_resume(resume_text)

        return {

            "ats_score": ats_result["score"],

            "ats_breakdown": ats_result["breakdown"],

            "analysis": ai_result

        }

    finally:

        os.remove(pdf_path)


if __name__ == "__main__":
    app.run(debug=True)