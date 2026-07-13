import os
import json

import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text):
    """
    Sends resume text to Gemini and returns structured analysis.
    """

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume.

Return ONLY valid JSON.

Use this exact structure:

{{
    "resume_score": 85,
    "strengths": [
        "...",
        "...",
        "..."
    ],
    "weaknesses": [
        "...",
        "...",
        "..."
    ],
    "suggestions": [
        "...",
        "...",
        "..."
    ],
    "summary": "Short professional summary."
}}

Resume:

{resume_text}
"""

    try:

        response = model.generate_content(prompt)

        text = response.text.strip()

        # Remove markdown if Gemini wraps JSON
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)

    except Exception as e:

        print("Gemini Error:", e)

        # Fallback response
        return {
            "resume_score": 0,
            "strengths": [],
            "weaknesses": [],
            "suggestions": [
                "Unable to analyze resume. Please try again."
            ],
            "summary": "Analysis failed."
        }