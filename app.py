import streamlit as st
import pandas as pd
import uuid
from datetime import datetime

# In-memory database
if "complaints" not in st.session_state:
    st.session_state.complaints = []

# AI-based categorization and priority prediction
def categorize_and_prioritize(complaint_text):
    text = complaint_text.lower()
    if "internet" in text or "wifi" in text:
        category = "Technical"
    elif "bill" in text or "payment" in text:
        category = "Billing"
    elif "service" in text or "delay" in text:
        category = "Service"
    else:
        category = "General"

    if "urgent" in text or "immediately" in text or "not working" in text:
        priority = "High"
    elif "slow" in text or "issue" in text:
        priority = "Medium"
    else:
        priority = "Low"

    return category, priority

# Ticket generator
def create_ticket(user, text):
    category, priority = categorize_and_prioritize(text)
    ticket_id = str(uuid.uuid4())[:8]
    return {
        "Ticket ID": ticket_id,
        "User": user,
        "Complaint": text,
        "Category": category,
        "Priority": priority,
        "Status": "Registered",
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

# Streamlit UI
st.set_page_config("Complaint Management System", layout="wide")
st.title("🤖 AI Complaint Management System")

tab1, tab2, tab3 = st.tabs(["📝 Submit Complaint", "📋 My Complaints", "🛠 Admin Dashboard"])

# Tab 1: Submit Complaint
with tab1:
    st.subheader("📝 Submit a New Complaint")
    user_name = st.text_input("Your Name")
    complaint_text = st.text_area("Describe Your Complaint")

    if st.button("Submit"):
        if user_name and complaint_text:
            ticket = create_ticket(user_name, complaint_text)
            st.session_state.complaints.append(ticket)
            st.success(f"✅ Complaint registered. Ticket ID: {ticket['Ticket ID']}")
        else:
            st.error("Please provide both your name and a complaint.")

# Tab 2: Track My Complaints
with tab2:
    st.subheader("📋 Track Your Complaints")
    query_name = st.text_input("Enter your name to view your complaints")
    if query_name:
        results = [c for c in st.session_state.complaints if c["User"].lower() == query_name.lower()]
        if results:
            st.dataframe(pd.DataFrame(results))
        else:
            st.warning("No complaints found for this name.")

# Tab 3: Admin Dashboard
with tab3:
    st.subheader("🛠 Admin Dashboard")
    if st.session_state.complaints:
        df = pd.DataFrame(st.session_state.complaints)
        st.dataframe(df.sort_values(by="Timestamp", ascending=False), use_container_width=True)

        st.subheader("📊 Complaint Category Distribution")
        st.bar_chart(df["Category"].value_counts())

        st.subheader("🔥 Priority Level Distribution")
        st.bar_chart(df["Priority"].value_counts())
    else:
        st.info("No complaints submitted yet.")
