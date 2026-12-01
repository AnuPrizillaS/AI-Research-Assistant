
from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_report(topic, summary, search_results):

    sources = ""

    for i, result in enumerate(search_results, start=1):
        sources += f"""
        {i}. {result['title']}
           URL: {result['url']}
        """

    prompt = f"""
    You are a professional research report writer.

    Research Topic: {topic}

    Research Summary:
    {summary}

    Sources:
    {sources}

    Create a professional research report containing:

    1. Title
    2. Abstract
    3. Introduction
    4. Background and Overview
    5. Key Findings
    6. Applications
    7. Challenges and Limitations
    8. Future Scope
    9. Conclusion
    10. References

    Important instructions:
    - Use clear and professional language.
    - Organize the report with proper headings.
    - Use the provided summary as the main information source.
    - Do not invent statistics, dates, or facts.
    - If information is unavailable, mention that it was not found.
    - Include the supplied source URLs in the references.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Report generation error: {e}"
