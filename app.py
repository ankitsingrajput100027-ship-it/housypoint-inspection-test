# app.py — Housypoint Inspection Test (Branded + 30-min Timer + Auto Lock)

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path

# ------------ CONFIG ------------
st.set_page_config(page_title="Housypoint Inspection Test", page_icon="🧰", layout="centered")

ADMIN_KEY = "housypoint-admin-123"              # <— change this
DATA_FILE = "housypoint_submissions.csv"
TEST_DURATION_MINUTES = 30                      # <— timer (minutes)

# Brand colors (adjust if you like)
PRIMARY = "#0B74DE"      # Housypoint blue (buttons, accents)
ACCENT  = "#E6F3FC"      # Light blue background
TEXT    = "#0A2540"      # Dark text

# ------------ STYLES ------------
st.markdown(
    f"""
    <style>
        :root {{
            --hp-primary: {PRIMARY};
            --hp-accent: {ACCENT};
            --hp-text: {TEXT};
        }}
        .hp-header {{
            display:flex; align-items:center; gap:14px; margin: 8px 0 20px 0;
        }}
        .hp-title {{
            font-size: 26px; font-weight: 700; color: var(--hp-text);
            margin: 0; line-height: 1.2;
        }}
        .hp-sub {{
            color:#4b5563; margin-top:4px;
        }}
        .hp-banner {{
            background: var(--hp-accent);
            border: 1px solid #dbeafe;
            padding: 14px 16px; border-radius: 12px; margin: 8px 0 18px 0;
        }}
        .hp-timer {{
            font-weight:700; color: var(--hp-primary);
        }}
        .hp-section h3 {{
            margin-top: 18px; margin-bottom: 8px;
        }}
        /* Buttons */
        div.stButton > button:first-child {{
            background-color: var(--hp-primary) !important;
            color: white !important; border: 0 !important;
            border-radius: 10px; padding: 0.6rem 1rem; font-weight: 600;
        }}
        /* Radio/textarea borders */
        .stRadio > div > label, textarea, input[type="text"] {{
            border-radius: 10px !important;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# ------------ HEADER ------------
logo_path = Path("logo.png")
with st.container():
    st.markdown('<div class="hp-header">', unsafe_allow_html=True)
    if logo_path.exists():
        st.image(str(logo_path), width=56)
    st.markdown(
        '<div><div class="hp-title">Housypoint Employee Inspection Knowledge Test</div>'
        '<div class="hp-sub">MCQs are auto-scored. Long answers are recorded for manual review.</div></div>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

# ------------ TIMER ------------
# Store the start and deadline in session_state. First time visitor → set now.
if "deadline" not in st.session_state:
    st.session_state.deadline = datetime.utcnow() + timedelta(minutes=TEST_DURATION_MINUTES)
if "locked" not in st.session_state:
    st.session_state.locked = False
if "submitted" not in st.session_state:
    st.session_state.submitted = False

def time_left_text():
    remaining = st.session_state.deadline - datetime.utcnow()
    secs = int(remaining.total_seconds())
    if secs <= 0:
        return "00:00", 0
    m = secs // 60
    s = secs % 60
    return f"{m:02d}:{s:02d}", secs

time_str, secs_left = time_left_text()
if secs_left <= 0 and not st.session_state.locked:
    st.session_state.locked = True  # hard lock when time is up

# Display timer banner
with st.container():
    st.markdown(
        f"""
        <div class="hp-banner">
            ⏱️ <span class="hp-timer">Time Left: {time_str}</span>
            <div style="font-size:13px;color:#475569;margin-top:6px;">
                The test auto-locks when the timer hits 00:00.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------ CANDIDATE INFO ------------
st.subheader("Candidate Information")
name = st.text_input("Full Name", placeholder="e.g., Ankit Singh", disabled=st.session_state.locked or st.session_state.submitted)
emp_id = st.text_input("Employee ID", placeholder="e.g., HP-042", disabled=st.session_state.locked or st.session_state.submitted)
email = st.text_input("Email (optional)", placeholder="e.g., ankit@example.com", disabled=st.session_state.locked or st.session_state.submitted)

# A simple helper to disable inputs if locked or submitted
DISABLED = st.session_state.locked or st.session_state.submitted

st.divider()

# ------------ QUESTIONS ------------
st.subheader("Section A – Observation & Identification (6 Questions – 2 Marks Each)")
q1 = st.radio("1. During a tile inspection, a “hollow sound” when tapped usually indicates:",
              ["Tile colour defect", "Improper bonding or air gap below tile", "Excess grout", "Water seepage only"],
              index=None, key="q1", disabled=DISABLED)
q2 = st.radio("2. Before starting water testing in a bathroom, what should be done?",
              ["Close all drains", "Seal all tile joints", "Check slope and drainage outlet flow direction", "Apply waterproof coating again"],
              index=None, key="q2", disabled=DISABLED)
q3 = st.radio("3. Efflorescence on wall tiles indicates:",
              ["Poor tile quality", "Paint peeling", "Water ingress from behind the surface", "Fungal attack"],
              index=None, key="q3", disabled=DISABLED)
q4 = st.radio("4. Which tool is most suitable for measuring carpet area during inspection?",
              ["Hammer", "Moisture meter", "Laser measuring device", "Crack width gauge"],
              index=None, key="q4", disabled=DISABLED)
q5 = st.radio("5. If a UPVC door frame is fixed flush with the wall without drip edges, the most likely issue is:",
              ["Noise leakage", "Air pressure imbalance", "Water backflow toward wall or roof joint", "Cracking of plaster"],
              index=None, key="q5", disabled=DISABLED)
q6 = st.radio("6. What is the best way to confirm plumbing line leakage in concealed walls?",
              ["Hammer the tiles", "Use moisture meter and observe damp patches", "Replace all fittings", "Repaint and observe after drying"],
              index=None, key="q6", disabled=DISABLED)

st.subheader("Section B – Material & Repair Knowledge (5 Questions – 2 Marks Each)")
q7  = st.radio("7. For sealing gaps near a drain or around AC pipes, which material is preferred?",
               ["POP mix", "Silicone sealant / polyurethane sealant", "Paint thinner", "White cement only"],
               index=None, key="q7", disabled=DISABLED)
q8  = st.radio("8. What is the primary purpose of primer before applying waterproof coating?",
               ["Improve adhesion and surface grip", "Add shine to the surface", "Cover cracks", "Reduce waterproofing material cost"],
               index=None, key="q8", disabled=DISABLED)
q9  = st.radio("9. Correct sequence for repairing a cracked bathroom tile joint:",
               ["Clean → Fill with sealant → Test water flow",
                "Paint → Apply grout → Seal edges",
                "Clean → Apply waterproof layer → Tile → Grout",
                "Hammer tile → Replace pipe → Repaint"],
               index=None, key="q9", disabled=DISABLED)
q10 = st.radio("10. For external wall leakage, the most recommended product type is:",
               ["Oil paint", "Cement slurry", "Elastomeric waterproof coating", "POP paste"],
               index=None, key="q10", disabled=DISABLED)
q11 = st.radio("11. You observe gaps in parapet wall tiles. The first step should be:",
               ["Apply waterproof coat immediately", "Identify and mark missing tile zones for repair", "Clean and ignore", "Repaint the area"],
               index=None, key="q11", disabled=DISABLED)

st.subheader("Section C – Reporting & Professional Practice (4 Questions – 2 Marks Each)")
q12 = st.radio("12. Which should not be included in the inspection summary report?",
               ["Defect locations and photos", "Materials required for repair", "Worker names and salaries", "Recommended actions"],
               index=None, key="q12", disabled=DISABLED)
q13 = st.radio("13. While documenting leakage, which detail is most critical for report clarity?",
               ["Source and path of water ingress", "Room paint shade", "Contractor’s name", "Type of door hinge"],
               index=None, key="q13", disabled=DISABLED)
q14 = st.radio("14. How should an inspector record tile issues in the Housypoint app?",
               ["Separate count of cracked, hollow, stained, and broken tiles", "Only take a photo", "Mention 'tiles need replacement'", "Skip minor issues"],
               index=None, key="q14", disabled=DISABLED)
q15 = st.radio("15. In case of a client dispute during inspection, the employee should:",
               ["Argue and prove their point",
                "Politely note client concern, inform the team lead, and document it in the report",
                "Ignore client and finish inspection",
                "Leave site immediately"],
               index=None, key="q15", disabled=DISABLED)

st.subheader("Section D – Long Answer Questions (5 Questions – 4 Marks Each)")
q16 = st.text_area("16. Explain the step-by-step process of bathroom leakage inspection (slope test, tile inspection, plumbing checks, documentation).", height=140, disabled=DISABLED)
q17 = st.text_area("17. Dampness in the ceiling below an upper floor bathroom: causes, how to confirm the source, repair recommendations.", height=140, disabled=DISABLED)
q18 = st.text_area("18. Standard method for roof slab waterproofing inspection (surface prep, ponding test, cracks/gaps, drain sealing).", height=140, disabled=DISABLED)
q19 = st.text_area("19. Paint peeling & fungal growth on external walls: technical cause, correct repair steps, preventive maintenance.", height=140, disabled=DISABLED)
q20 = st.text_area("20. Write a professional inspection summary report for a 2BHK flat (structure, key points, photos/remarks/materials).", height=140, disabled=DISABLED)

# ------------ ANSWER KEY & SCORING ------------
ANSWER_KEY = {
    "q1": "Improper bonding or air gap below tile",
    "q2": "Check slope and drainage outlet flow direction",
    "q3": "Water ingress from behind the surface",
    "q4": "Laser measuring device",
    "q5": "Water backflow toward wall or roof joint",
    "q6": "Use moisture meter and observe damp patches",
    "q7": "Silicone sealant / polyurethane sealant",
    "q8": "Improve adhesion and surface grip",
    "q9": "Clean → Apply waterproof layer → Tile → Grout",
    "q10": "Elastomeric waterproof coating",
    "q11": "Identify and mark missing tile zones for repair",
    "q12": "Worker names and salaries",
    "q13": "Source and path of water ingress",
    "q14": "Separate count of cracked, hollow, stained, and broken tiles",
    "q15": "Politely note client concern, inform the team lead, and document it in the report",
}

def compute_mcq_score():
    score = 0
    responses = {}
    for key, correct in ANSWER_KEY.items():
        choice = st.session_state.get(key)
        responses[key] = choice
        if choice == correct:
            score += 2
    return score, responses

# ------------ SUBMIT / LOCK LOGIC ------------
col1, col2 = st.columns(2)
with col1:
    submit = st.button("✅ Submit Test", disabled=DISABLED or (not name) or (not emp_id))
with col2:
    cancel = st.button("🔁 Reset (clears your answers)", disabled=st.session_state.submitted)

if cancel:
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()

# Hard lock UI message
if st.session_state.locked and not st.session_state.submitted:
    st.error("Time is up. The test is locked. You can no longer edit or submit.")

if submit and not st.session_state.locked:
    # Validate MCQs answered
    unanswered = [k for k in ANSWER_KEY if st.session_state.get(k) is None]
    if unanswered:
        st.error("Please answer all MCQs before submitting.")
    else:
        mcq_score, mcq_responses = compute_mcq_score()
        total_mcq = 30

        row = {
            "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
            "name": name,
            "employee_id": emp_id,
            "email": email,
            "mcq_score": mcq_score,
            "mcq_total": total_mcq,
            "grade_band": (
                "⭐ Expert Inspector" if mcq_score >= 26 else
                "✅ Skilled Inspector" if mcq_score >= 21 else
                "⚙️ Average Knowledge" if mcq_score >= 16 else
                "📘 Re-training Required"
            ),
            # MCQ responses
            **{k: mcq_responses[k] for k in ANSWER_KEY.keys()},
            # Long answers
            "q16": q16, "q17": q17, "q18": q18, "q19": q19, "q20": q20,
        }

        # Save to CSV
        try:
            df_old = pd.read_csv(DATA_FILE)
            df_new = pd.concat([df_old, pd.DataFrame([row])], ignore_index=True)
        except Exception:
            df_new = pd.DataFrame([row])
        df_new.to_csv(DATA_FILE, index=False)

        st.session_state.submitted = True
        st.success("🎉 Submission received!")
        st.metric("MCQ Score", f"{mcq_score}/{total_mcq}")
        st.write("**Performance Band:**", row["grade_band"])
        st.download_button(
            "⬇️ Download your submission (CSV row)",
            data=pd.DataFrame([row]).to_csv(index=False),
            file_name=f"{emp_id}_{name.replace(' ', '_')}_submission.csv",
            mime="text/csv"
        )

# ------------ ADMIN PANEL ------------
st.divider()
st.subheader("🔐 Admin Panel")
admin_try = st.text_input("Enter Admin Key to view/download all submissions", type="password")
if admin_try == ADMIN_KEY:
    st.success("Admin access granted.")
    try:
        df = pd.read_csv(DATA_FILE)
        st.dataframe(df, use_container_width=True, height=420)
        st.download_button("⬇️ Download all submissions (CSV)", df.to_csv(index=False), file_name="all_housypoint_submissions.csv", mime="text/csv")
    except FileNotFoundError:
        st.warning("No submissions found yet.")
elif admin_try:
    st.error("Invalid admin key.")
