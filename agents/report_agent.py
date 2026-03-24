import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="Api Key Here")
model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_report(insights_text):
    prompt = f"""
You are a business consultant.

Create a professional report using the insights below.

Structure:
1. Executive Summary
2. Key Findings
3. Recommendations

Make it:
- Clear
- Professional
- Well-structured
- Easy to read

Insights:
{insights_text}
"""

    response = model.generate_content(prompt)
    return response.text