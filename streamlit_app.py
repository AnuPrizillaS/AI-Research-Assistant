
import os
import streamlit as st
from dotenv import load_dotenv

# Load API key from .env when running locally
load_dotenv()

# Load API key from Streamlit Cloud Secrets when deployed
try:
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

# Import the three research agents
from agents.search_agent import search_web
from agents.summarizer_agent import summarize_results
from agents.report_agent import generate_report

# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔍",
    layout="wide"
)

# Application heading
st.title("🔍 AI Research Assistant")
st.subheader("Your Intelligent Multi-Agent Research Companion")

st.write(
    "Enter a research topic. Our AI agents will search, "
    "summarize and generate a professional research report."
)

# Topic input
topic = st.text_area(
    "Research Topic",
    placeholder="Example: Impact of Artificial Intelligence on Education"
)

# Generate report
if st.button("Generate Research Report", type="primary"):

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        try:
            with st.spinner("AI agents are working..."):

                # Agent 1: Search
                st.write("🔎 Web Search Agent is searching...")
                results = search_web(topic)

                if not results:
                    st.warning("No search results found.")
                    st.stop()

                # Agent 2: Summarization
                st.write("📝 Summarization Agent is preparing...")
                summary = summarize_results(topic, results)

                # Agent 3: Report generation
                st.write("📄 Report Generation Agent is working...")
                report = generate_report(topic, summary, results)

            st.success("Research report generated successfully!")

            st.header("Research Summary")
            st.markdown(summary)

            st.header("Generated Research Report")
            st.markdown(report)

            # Download report
            st.download_button(
                "Download Research Report",
                data=report,
                file_name="research_report.md",
                mime="text/markdown"
            )

            # Display sources
            st.header("Sources")

            for i, result in enumerate(results, 1):
                title = result.get("title", "Source")
                url = result.get("url", "")

                if url:
                    st.markdown(f"{i}. [{title}]({url})")

        except Exception as e:
            st.error(f"Report generation failed: {e}")
