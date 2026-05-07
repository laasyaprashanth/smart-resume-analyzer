"""
Smart Resume Analyzer — Streamlit web app.

Run:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from resume_parser import parse_resume
from analyzer import analyze_resume
from skills_database import COURSES, RESUME_VIDEOS, INTERVIEW_VIDEOS


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Resume Analyzer",
    page_icon="📄",
    layout="wide",
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f4e79;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        text-align: center;
        color: #555;
        margin-bottom: 2rem;
    }
    .skill-tag {
        display: inline-block;
        background: #e3f2fd;
        color: #0d47a1;
        padding: 4px 12px;
        margin: 3px;
        border-radius: 16px;
        font-size: 0.85rem;
    }
    .missing-tag {
        display: inline-block;
        background: #ffebee;
        color: #b71c1c;
        padding: 4px 12px;
        margin: 3px;
        border-radius: 16px;
        font-size: 0.85rem;
    }
    .info-box {
        background: #f5f5f5;
        padding: 12px 16px;
        border-radius: 8px;
        border-left: 4px solid #1f4e79;
        margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HELPERS ----------------

def score_gauge(score: int, title: str = "Resume Score"):
    """Render a Plotly gauge for the score."""
    if score >= 80:
        color = "#2e7d32"  # green
    elif score >= 60:
        color = "#f9a825"  # amber
    else:
        color = "#c62828"  # red
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": title},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": color},
            "steps": [
                {"range": [0, 60], "color": "#ffebee"},
                {"range": [60, 80], "color": "#fff8e1"},
                {"range": [80, 100], "color": "#e8f5e9"},
            ],
        },
    ))
    fig.update_layout(height=280, margin=dict(l=20, r=20, t=40, b=20))
    return fig


def render_skill_tags(skills, missing=False):
    if not skills:
        st.write("_None detected._")
        return
    cls = "missing-tag" if missing else "skill-tag"
    html = "".join(f'<span class="{cls}">{s}</span>' for s in skills)
    st.markdown(html, unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("📄 Resume Analyzer")
    st.markdown("Upload your resume and get an instant analysis.")
    st.markdown("---")
    st.markdown("**How it works**")
    st.markdown(
        "1. Upload PDF/DOCX  \n"
        "2. (Optional) Paste a job description  \n"
        "3. Get score, skills, and recommendations"
    )
    st.markdown("---")
    st.caption("Built with Streamlit • NLP • TF-IDF")


# ---------------- HEADER ----------------
st.markdown('<div class="main-header">Smart Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-powered resume scoring, skill extraction, and recommendations</div>', unsafe_allow_html=True)


# ---------------- INPUTS ----------------
col1, col2 = st.columns([1, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx"],
        help="Supports PDF and DOCX up to a few MB.",
    )

with col2:
    jd_text = st.text_area(
        "Job description (optional)",
        height=150,
        placeholder="Paste a job description here to see how well your resume matches...",
    )

analyze_btn = st.button("Analyze Resume", type="primary", use_container_width=True)


# ---------------- ANALYSIS ----------------
if analyze_btn:
    if uploaded_file is None:
        st.error("Please upload a resume first.")
        st.stop()

    with st.spinner("Parsing and analyzing..."):
        try:
            resume_text = parse_resume(uploaded_file.read(), uploaded_file.name)
        except ValueError as e:
            st.error(str(e))
            st.stop()

        if not resume_text:
            st.error("Could not extract any text. Your PDF might be image-based — try a text-based PDF or DOCX.")
            st.stop()

        report = analyze_resume(resume_text, jd_text)

    st.success("Analysis complete!")

    # ---- Personal info ----
    st.subheader("👤 Personal Information")
    info_cols = st.columns(2)
    with info_cols[0]:
        st.markdown(f"**Name:** {report['name'] or '_Not detected_'}")
        st.markdown(f"**Email:** {report['email'] or '_Not detected_'}")
        st.markdown(f"**Phone:** {report['phone'] or '_Not detected_'}")
    with info_cols[1]:
        st.markdown(f"**LinkedIn:** {report['linkedin'] or '_Not detected_'}")
        st.markdown(f"**GitHub:** {report['github'] or '_Not detected_'}")
        st.markdown(f"**Word count:** {report['word_count']}")

    st.markdown("---")

    # ---- Score gauge ----
    sc1, sc2 = st.columns([1, 1])
    with sc1:
        st.plotly_chart(score_gauge(report["score"]), use_container_width=True)
    with sc2:
        if "jd_match" in report:
            st.plotly_chart(score_gauge(int(report["jd_match"]), "Job Description Match"),
                            use_container_width=True)
        else:
            st.info("💡 Paste a job description above to see how well your resume matches it.")

    st.markdown("---")

    # ---- Predicted field ----
    st.subheader("🎯 Predicted Field")
    st.markdown(
        f'<div class="info-box"><b>Most likely domain:</b> {report["predicted_field"]}</div>',
        unsafe_allow_html=True,
    )
    counts_df = pd.DataFrame(
        list(report["field_counts"].items()), columns=["Field", "Skills Matched"]
    ).sort_values("Skills Matched", ascending=True)
    fig = go.Figure(go.Bar(
        x=counts_df["Skills Matched"],
        y=counts_df["Field"],
        orientation="h",
        marker_color="#1f4e79",
    ))
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=20, b=20),
                      xaxis_title="Skills matched")
    st.plotly_chart(fig, use_container_width=True)

    # ---- Skills found ----
    st.subheader("✅ Skills Detected")
    render_skill_tags(report["skills_found"])

    # ---- Skills missing for predicted field ----
    if report["skills_missing"]:
        st.subheader(f"📚 Recommended Skills to Add ({report['predicted_field']})")
        st.caption("Common skills in your field that aren't yet on your resume.")
        render_skill_tags(report["skills_missing"], missing=True)

    # ---- JD missing keywords ----
    if "jd_missing_keywords" in report and report["jd_missing_keywords"]:
        st.subheader("🔑 Keywords Missing from Job Description")
        st.caption("Important terms from the JD that don't appear in your resume.")
        render_skill_tags(report["jd_missing_keywords"], missing=True)

    st.markdown("---")

    # ---- Suggestions ----
    st.subheader("💡 Suggestions to Improve")
    if report["suggestions"]:
        for s in report["suggestions"]:
            st.markdown(f"- {s}")
    else:
        st.success("Your resume covers all the basics well — great job!")

    # ---- Course recommendations ----
    field = report["predicted_field"]
    if field in COURSES:
        st.subheader(f"🎓 Recommended Courses for {field}")
        for name, url in COURSES[field]:
            st.markdown(f"- [{name}]({url})")

    # ---- Videos ----
    st.markdown("---")
    vc1, vc2 = st.columns(2)
    with vc1:
        st.subheader("📺 Resume Writing Tips")
        for title, url in RESUME_VIDEOS:
            st.markdown(f"- [{title}]({url})")
    with vc2:
        st.subheader("🎤 Interview Prep")
        for title, url in INTERVIEW_VIDEOS:
            st.markdown(f"- [{title}]({url})")

    # ---- Raw text expander ----
    with st.expander("View extracted resume text"):
        st.text(resume_text)
