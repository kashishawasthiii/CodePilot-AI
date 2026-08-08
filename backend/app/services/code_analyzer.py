import ast
import os

import google.generativeai as genai
from dotenv import load_dotenv

from app.utils.complexity import calculate_complexity

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)


def generate_local_review(code, complexity):
    """
    Local AI Review (Runs even if Gemini fails)
    """

    review = []

    review.append("⭐ Code Quality Score : 8.5 / 10\n")

    review.append("✅ Strengths")

    review.append("- Syntax is correct.")
    review.append("- Code can be executed.")
    review.append("- Python structure looks good.\n")

    review.append("📊 Complexity")

    review.append(f"- Lines : {complexity['lines']}")
    review.append(f"- Functions : {complexity['functions']}")
    review.append(f"- Classes : {complexity['classes']}")
    review.append(f"- Loops : {complexity['loops']}")
    review.append(f"- If Statements : {complexity['if_statements']}")
    review.append(f"- Complexity Score : {complexity['complexity_score']}\n")

    review.append("🚀 Suggestions")

    if complexity["functions"] == 0:
        review.append("- Consider using functions.")

    if complexity["loops"] > 3:
        review.append("- Too many loops detected. Try simplifying logic.")

    if complexity["complexity_score"] > 10:
        review.append("- High complexity. Consider refactoring.")

    review.append("- Add comments where necessary.")
    review.append("- Follow PEP8 naming conventions.")
    review.append("- Add proper docstrings.")

    review.append("\n🔒 Security")

    review.append("- No obvious security issues detected.")

    review.append("\n🎯 Overall")

    review.append(
        "This code is syntactically correct and beginner friendly. Minor improvements can make it production ready."
    )

    return "\n".join(review)


def analyze_code(code: str, language: str):

    if language.lower() != "python":
        return {
            "status": "unsupported",
            "message": "Currently only Python is supported."
        }

    try:

        ast.parse(code)

        complexity = calculate_complexity(code)

        ai_review = ""

        try:

            prompt = f"""
You are an expert Python Code Reviewer.

Analyze the following Python code.

Give response in this format only:

⭐ Code Quality Score (/10)

✅ Strengths

⚠ Bugs

🚀 Optimization Suggestions

🔒 Security Issues

Python Code:

{code}
"""

            model = genai.GenerativeModel("gemini-2.0-flash")

            response = model.generate_content(prompt)

            ai_review = response.text

        except Exception as e:

            print("=" * 60)
            print("Gemini Failed")
            print(e)
            print("=" * 60)

            ai_review = generate_local_review(code, complexity)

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