
import streamlit as st
from backend import research_topic


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Research Lab | AI",
    page_icon="🧠",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

.hero {
    text-align: center;
    padding: 35px 10px;
}

.hero h1 {
    font-size: 48px;
    font-weight: 750;
}

.hero p {
    color: #9ca3af;
    font-size: 17px;
}

.agent-card {
    background: #1c2230;
    border: 1px solid #343b4b;
    border-radius: 12px;
    padding: 18px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <h1>🧠 Research Lab</h1>
    <p>Your personal multi-agent AI research assistant.</p>
</div>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:
    st.title("Research Lab")
    st.caption("Powered by LangGraph + Gemini")

    st.divider()

    st.markdown("### About")
    st.write(
        "An autonomous research workflow that "
        "searches, analyses, writes and critiques "
        "research reports."
    )

    st.divider()
    st.caption("AI Research Assistant | 2026")


# TOPIC INPUT
st.subheader("What would you like to research?")

topic = st.text_area(
    "Research topic",
    placeholder="Example: Future of Neural Networks...",
    height=100,
    label_visibility="collapsed"
)

run_button = st.button(
    "🚀 Start Research",
    use_container_width=True,
    type="primary"
)


# RESEARCH EXECUTION
if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        st.divider()
        st.subheader("Research Progress")

        progress = st.empty()
        status = st.status(
            "Initializing research agents...",
            expanded=True
        )

        def update_progress(message):
            progress.info(f"⚙️ {message}")
            status.write(message)

        with st.spinner("Research in progress..."):

            result = research_topic(
                topic,
                progress_callback=update_progress
            )

        if result["status"] == "success":

            status.update(
                label="Research completed!",
                state="complete",
                expanded=False
            )

            st.success("Your research report is ready!")

            # REPORT
            st.divider()
            st.subheader("📄 Research Report")

            st.markdown(result["report"])

            st.download_button(
                label="⬇️ Download Report",
                data=result["report"],
                file_name="research_report.md",
                mime="text/markdown"
            )

            # RESEARCH ANALYSIS
            with st.expander("🔍 Research Analysis"):
                st.markdown(result["research"])

            # CRITIC FEEDBACK
            with st.expander("🧐 Critic Feedback"):
                st.markdown(result["critique"])

        else:

            status.update(
                label="Research failed",
                state="error"
            )

            st.error(result["error"])


# FOOTER
st.divider()

st.caption(
    "Research Lab • Multi-Agent AI System • Built with Python"
)
