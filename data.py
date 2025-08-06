import pandas as pd
from datetime import datetime, timedelta
import random
import uuid

# Sample users, complaints, and agents
users = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
agents = ["Agent_John", "Agent_Emily", "Agent_Raj", "Agent_Sara"]
complaints = [
    "My internet is not working properly, please fix it immediately.",
    "I have an issue with my last bill. The amount is incorrect.",
    "The technician did not arrive on time, bad service.",
    "Wifi speed is too slow since last week.",
    "Need help with account login. Not urgent.",
    "Service outage in my area, fix urgently!",
    "Payment was deducted but not reflected.",
    "I'm facing frequent disconnections in the internet.",
    "Why is my bill higher this month?",
    "No response from support team yet.",
    "App crashes frequently when I try to log in.",
    "Need urgent help with installation.",
    "Refund not processed even after confirmation.",
    "Chatbot gave wrong response multiple times.",
    "Equipment delivered is faulty."
]

# Categorization, priority, and assignment rules
def categorize_and_prioritize(text):
    text = text.lower()
    if "internet" in text or "wifi" in text or "disconnections" in text:
        category = "Technical"
    elif "bill" in text or "payment" in text or "refund" in text:
        category = "Billing"
    elif "service" in text or "technician" in text or "delivery" in text:
        category = "Service"
    elif "app" in text or "login" in text or "crashes" in text:
        category = "Software"
    else:
        category = "General"

    if any(word in text for word in ["urgent", "immediately", "not working", "fix", "emergency", "outage"]):
        priority = "High"
    elif any(word in text for word in ["slow", "issue", "problem", "crash"]):
        priority = "Medium"
    else:
        priority = "Low"

    return category, priority

# Generate dataset
data = []
for _ in range(50):
    user = random.choice(users)
    complaint = random.choice(complaints)
    category, priority = categorize_and_prioritize(complaint)
    ticket_id = str(uuid.uuid4())[:8]
    status = random.choice(["Registered", "In Progress", "Resolved", "Under Review"])
    assigned_to = random.choice(agents) if status != "Registered" else None
    notification_sent = random.choice(["Yes", "No"])
    escalation = "Yes" if priority == "High" and status != "Resolved" else "No"
    timestamp = (datetime.now() - timedelta(days=random.randint(0, 10))).strftime("%Y-%m-%d %H:%M:%S")

    data.append({
        "Ticket ID": ticket_id,
        "User": user,
        "Complaint": complaint,
        "Category": category,
        "Priority": priority,
        "Status": status,
        "Assigned To": assigned_to,
        "Notification Sent": notification_sent,
        "Escalated": escalation,
        "Timestamp": timestamp
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("complaint_dataset.csv", index=False)
print("Dataset saved as complaint_dataset.csv")
