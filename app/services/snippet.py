def generate_snippet(text, query_tokens, window=80):
    """
    Return a short snippet around the first matching query token.
    """
    lower_text = text.lower()

    for token in query_tokens:
        index = lower_text.find(token.lower())
        if index != -1:
            start = max(0, index - window)
            end = min(len(text), index + len(token) + window)

            snippet = text[start:end].strip()

            if start > 0:
                snippet = "..." + snippet
            if end < len(text):
                snippet = snippet + "..."

            return snippet

    # fallback if no token found
    return text[:160] + "..." if len(text) > 160 else text