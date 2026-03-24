import google.generativeai as genai

# Configure Gemini (use env variable later)
genai.configure(api_key="Api Key Here")
model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_data(df):
    summary = f"""
Shape: {df.shape}
Columns: {list(df.columns)}

Sample Data:
{df.head().to_string()}

Statistics:
{df.describe().to_string()}
"""

    prompt = f"""
You are a data analyst.

Analyze the dataset and provide:
1. Key metrics
2. Trends
3. Important observations

Data Summary:
{summary}
"""

    response = model.generate_content(prompt)
    return response.text