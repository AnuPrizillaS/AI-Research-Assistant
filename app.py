
import gradio as gr
import tempfile
import re
import html
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from agents.search_agent import search_web
from agents.summarizer_agent import summarize_results
from agents.report_agent import generate_report


def create_pdf(report):

    fd, pdf_path = tempfile.mkstemp(
        suffix=".pdf",
        prefix="research_report_"
    )
    os.close(fd)

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=0.7 * inch,
        leftMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=18,
        leading=24,
        spaceAfter=16
    )

    heading_style = ParagraphStyle(
        "ReportHeading",
        parent=styles["Heading2"],
        fontSize=13,
        leading=18,
        spaceBefore=12,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "ReportBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=15,
        spaceAfter=8
    )

    story = []

    for line in report.splitlines():

        line = line.strip()

        if not line:
            story.append(Spacer(1, 6))
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.*)", line)

        if heading_match:
            heading_text = heading_match.group(2)
            heading_text = html.escape(heading_text)
            heading_text = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                heading_text
            )

            if len(heading_match.group(1)) == 1:
                story.append(
                    Paragraph(heading_text, title_style)
                )
            else:
                story.append(
                    Paragraph(heading_text, heading_style)
                )

        else:
            line = re.sub(r"^[-*]\s+", "• ", line)
            line = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", line)
            line = html.escape(line).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")

            story.append(
                Paragraph(line, body_style)
            )

    doc.build(story)

    return pdf_path


def run_research(topic):

    if not topic or not topic.strip():
        return "Please enter a research topic.", "", "", None

    try:
        # Agent 1: Web Search
        search_results = search_web(topic)

        if not search_results:
            return "No search results found.", "", "", None

        # Agent 2: Summarization
        summary = summarize_results(topic, search_results)

        if summary.startswith("Summarization error:"):
            return summary, "", "", None

        # Prepare source links
        sources = "\n".join(
            [
                f"{i}. [{item['title']}]({item['url']})"
                for i, item in enumerate(search_results, start=1)
            ]
        )

        # Agent 3: Report Generation
        report = generate_report(
            topic,
            summary,
            search_results
        )

        if report.startswith("Report generation error:"):
            return summary, report, sources, None

        # Generate downloadable PDF
        pdf_path = create_pdf(report)

        return summary, report, sources, pdf_path

    except Exception as e:
        return f"An error occurred: {str(e)}", "", "", None


with gr.Blocks(
    title="AI Research Assistant"
) as demo:

    gr.Markdown(
        """
        # AI Research Assistant

        ### Your intelligent multi-agent research companion

        Enter a research topic. Our AI agents will search,
        summarize and generate a professional research report.
        """
    )

    topic_input = gr.Textbox(
        label="Research Topic",
        placeholder="Example: Artificial Intelligence in Education",
        lines=2
    )

    generate_button = gr.Button(
        "Generate Research Report",
        variant="primary"
    )

    gr.Markdown("## Research Summary")
    summary_output = gr.Markdown()

    gr.Markdown("## Generated Research Report")
    report_output = gr.Markdown()

    gr.Markdown("## Sources")
    sources_output = gr.Markdown()

    gr.Markdown("## Download Your Report")
    pdf_output = gr.File(
        label="Download Research Report PDF"
    )

    generate_button.click(
        fn=run_research,
        inputs=topic_input,
        outputs=[
            summary_output,
            report_output,
            sources_output,
            pdf_output
        ]
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())
