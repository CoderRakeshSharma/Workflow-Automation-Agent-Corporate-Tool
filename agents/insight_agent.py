import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="Api Key Here")
model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_insights(analysis_text):
    prompt = f"""
You are a senior business analyst.

Convert the following data analysis into clear business insights.

Focus on:
- Key findings
- Business impact
- Actionable insights

Make it:
- Simple
- Professional
- Easy to understand

Analysis:
{analysis_text}
"""

    response = model.generate_content(prompt)
    return response.text