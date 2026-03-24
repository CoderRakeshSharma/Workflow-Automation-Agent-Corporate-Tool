from utils.data_loader import load_data
from agents.analysis_agent import analyze_data
from agents.insight_agent import generate_insights
from agents.report_agent import generate_report
from utils.email_sender import send_email

file_path = "data/Sample_Data.xlsx"

df = load_data(file_path)

analysis = analyze_data(df)
insights = generate_insights(analysis)
report = generate_report(insights)

print("\n=== FINAL REPORT ===\n")
print(report)

# 📧 Email config
sender_email = "Sender Email"
sender_password = "Sender Password"
receiver_email = "Receiver Email"

send_email(
    sender_email,
    sender_password,
    receiver_email,
    "Automated Data Report",
    report
)