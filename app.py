import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Housypoint Inspection Test", page_icon="🧰", layout="centered")

ADMIN_KEY = "housypoint-admin-123"
DATA_FILE = "housypoint_submissions.csv"

st.title("🏗️ Housypoint Employee Inspection Knowledge Test")
st.caption("Answer all questions carefully. MCQs are auto-scored; long answers will be reviewed manually.")

if "submitted" not in st.session_state:
    st.session_state.submitted = False

# Employee details
st.subheader("Employee Information")
name = st.text_input("Full Name")
emp_id = st.text_input("Employee ID")
email = st.text_input("Email (optional)")

if not name or not emp_id:
    st.warning("Please fill your name and ID to begin.")
else:
    st.write("---")

    st.subheader("Section A – Observation & Identification (2 marks each)")
    q1 = st.radio("1. During a tile inspection, a 'hollow sound' when tapped usually indicates:",
                  ["Tile colour defect", "Improper bonding or air gap below tile", "Excess grout", "Water seepage only"])
    q2 = st.radio("2. Before starting water testing in a bathroom, what should be done?",
                  ["Close all drains", "Seal all tile joints", "Check slope and drainage outlet flow direction", "Apply waterproof coating again"])
    q3 = st.radio("3. Efflorescence on wall tiles indicates:",
                  ["Poor tile quality", "Paint peeling", "Water ingress from behind the surface", "Fungal attack"])

    st.subheader("Section B – Material & Repair Knowledge")
    q4 = st.radio("4. For sealing gaps near a drain or AC pipe, the best material is:",
                  ["POP mix", "Silicone sealant / polyurethane sealant", "Paint thinner", "White cement only"])
    q5 = st.radio("5. The primary purpose of primer before waterproofing is to:",
                  ["Improve adhesion and surface grip", "Add shine", "Cover cracks", "Reduce coating cost"])

    st.subheader("Section C – Reporting & Professional Practice")
    q6 = st.radio("6. Which should NOT be included in an inspection report?",
                  ["Defect photos", "Repair materials", "Worker salaries", "Recommended actions"])

    st.subheader("Section D – Long Answer Questions")
    q7 = st.text_area("7. Explain how you would inspect a bathroom for leakage step-by-step.")
    q8 = st.text_area("8. Describe how to inspect roof slab waterproofing effectively.")

    # Answer key for auto scoring
    ANSWERS = {
        q1: "Improper bonding or air gap below tile",
        q2: "Check slope and drainage outlet flow direction",
        q3: "Water ingress from behind the surface",
        q4: "Silicone sealant / polyurethane sealant",
        q5: "Improve adhesion and surface grip",
        q6: "Worker salaries"
    }

    if st.button("✅ Submit Test"):
        correct = sum([1 for q, a in ANSWERS.items() if q == a])
        score = correct * 2
        result = "⭐ Expert Inspector" if score >= 10 else "✅ Skilled Inspector" if score >= 8 else "⚙️ Average" if score >= 6 else "📘 Re-Training Required"
        st.session_state.submitted = True

        st.success(f"Test submitted! You scored {score}/12 marks.")
        st.info(f"Performance: {result}")

        # Save to CSV
        row = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "name": name,
            "employee_id": emp_id,
            "email": email,
            "score": score,
            "result": result,
            "q7_answer": q7,
            "q8_answer": q8
        }

        try:
            df_old = pd.read_csv(DATA_FILE)
            df_new = pd.concat([df_old, pd.DataFrame([row])], ignore_index=True)
        except:
            df_new = pd.DataFrame([row])
        df_new.to_csv(DATA_FILE, index=False)

# Admin access
st.divider()
st.subheader("🔐 Admin Panel")
admin_key = st.text_input("Enter Admin Key", type="password")
if admin_key == ADMIN_KEY:
    st.success("Access granted.")
    try:
        df = pd.read_csv(DATA_FILE)
        st.dataframe(df, use_container_width=True)
        st.download_button("⬇️ Download Submissions", data=df.to_csv(index=False), file_name="submissions.csv", mime="text/csv")
    except:
        st.warning("No submissions found yet.")
elif admin_key:
    st.error("Invalid admin key.")
