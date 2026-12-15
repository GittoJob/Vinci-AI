from duckduckgo_search import DDGS

def Search(query: str) -> str:
    """
    Search the internet for information.

    Args:
        SearchPrompt: The search query.
    """
    
    results = DDGS().text(query, max_results=10)

    context = "\n\n".join(
      f"Title: {r['title']}\n"
      f"URL: {r['href']}\n"
      f"Content: {r['body']}"
      for r in results
    )

    return results
