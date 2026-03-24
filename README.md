# 📊 AI Workflow Automation Agent

An end-to-end AI-powered workflow automation system that processes structured data, generates business insights, creates professional reports, and delivers them via automated email.

---

## 🚀 Features

- 📂 Supports CSV and Excel file inputs  
- 🧠 Multi-stage AI pipeline:
  - Data Analysis  
  - Insight Generation  
  - Report Creation  
- 📄 Generates structured business reports  
- 📧 Automatically sends reports via email  
- 🏗️ Modular architecture (agent-based design)  

---

## 🧠 Architecture

```
Data → Analysis Agent → Insight Agent → Report Agent → Email Delivery
```

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- Google Gemini API  
- SMTP (Email Automation)  

---

## 📂 Project Structure

```
workflow-agent/
│
├── main.py
├── agents/
│   ├── analysis_agent.py
│   ├── insight_agent.py
│   └── report_agent.py
│
├── utils/
│   ├── data_loader.py
│   └── email_sender.py
│
├── data/
│   └── Sample_Data.xlsx
│
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository
```
git clone https://github.com/your-username/workflow-agent.git
cd workflow-agent
```

### 2. Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```
pip install -r requirements.txt
```

### 4. Set API Key
```
setx GOOGLE_API_KEY "your_api_key"
```

Restart terminal after this.

---

## ▶️ Run the Project

```
python main.py
```

---

## 📧 Email Setup (Important)

- Enable **2-Step Verification** in your Google account  
- Generate an **App Password**  
- Use the App Password in code (not your actual Gmail password)

---

## 📸 Example Output

The system generates a structured business report including:

- Executive Summary  
- Key Findings  
- Recommendations  

And sends it via email automatically.

---

## 💡 Use Cases

- Business data analysis  
- Automated reporting systems  
- Sales and performance monitoring  
- Workflow automation  

---

## 📌 Future Improvements

- Add Streamlit UI  
- Dashboard visualization  
- Scheduling (daily automation)  
- PDF report export  

---

## 💼 Resume Highlight

Built an AI-powered workflow automation system that processes data, generates insights, creates structured business reports, and delivers them via automated email using a modular agent-based architecture.

---

⭐ If you found this useful, consider giving it a star!
