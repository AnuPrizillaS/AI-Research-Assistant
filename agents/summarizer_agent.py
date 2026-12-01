
from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def summarize_results(topic, search_results):

    if not search_results:
        return "No search results available to summarize."

    # Convert search results into readable text
    research_data = ""

    for i, result in enumerate(search_results, start=1):
        research_data += f"""
        Result {i}
        Title: {result['title']}
        Website: {result['url']}
        Information: {result['description']}
        """

    prompt = f"""
    You are an AI research summarization assistant.

    Research Topic: {topic}

    Below are the web search results:

    {research_data}

    Instructions:
    1. Identify the important information.
    2. Summarize the main findings.
    3. Remove repeated information.
    4. Organize the summary using headings.
    5. Use simple and clear language.
    6. Do not invent facts that are not supported by the search results.

    Generate a detailed research summary.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Summarization error: {e}"
