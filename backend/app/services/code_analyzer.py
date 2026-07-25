import ast
import os

import google.generativeai as genai
from dotenv import load_dotenv

from app.utils.complexity import calculate_complexity

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)


def analyze_code(code: str, language: str):

    if language.lower() != "python":
        return {
            "status": "unsupported",
            "message": "Currently only Python is supported."
        }

    try:

        ast.parse(code)

        complexity = calculate_complexity(code)

        ai_review = "AI Review not available."

        try:

            prompt = f"""
You are an expert Python Code Reviewer.

Analyze this Python code.

Return in this format:

⭐ Code Quality Score (/10)

✅ Strengths

⚠ Bugs

🚀 Optimization Suggestions

🔒 Security Issues

Python Code:

{code}
"""

            # Latest recommended flash model
            model = genai.GenerativeModel("gemini-2.0-flash")

            response = model.generate_content(prompt)

            ai_review = response.text

        except Exception as e:

            print("=" * 60)
            print("GEMINI ERROR")
            print(e)
            print("=" * 60)

            ai_review = f"""
AI Review temporarily unavailable.

Reason:

{str(e)}
"""

        return {
            "status": "success",
            "has_error": False,
            "message": "No syntax errors detected.",
            "complexity": complexity,
            "ai_review": ai_review
        }

    except SyntaxError as error:

        return {
            "status": "error",
            "has_error": True,
            "error_type": "SyntaxError",
            "error_message": error.msg,
            "line_number": error.lineno
        }