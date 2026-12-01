
from ddgs import DDGS
import time


def search_web(topic, max_results=8):

    queries = [
        topic,
        f"{topic} research benefits challenges"
    ]

    for query in queries:
        for attempt in range(2):
            try:
                search_tool = DDGS(timeout=20)

                results = search_tool.text(
                    query,
                    max_results=max_results
                )

                search_data = []

                for result in results:
                    search_data.append({
                        "title": result.get("title", ""),
                        "url": result.get("href", ""),
                        "description": result.get("body", "")
                    })

                if search_data:
                    print(f"Found {len(search_data)} search results.")
                    return search_data

                print(f"No results for: {query}")

            except Exception as e:
                print(f"Search attempt {attempt + 1} failed: {e}")
                time.sleep(2)

    print("Unable to retrieve web search results.")
    return []
