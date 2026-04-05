import math
from collections import Counter

def rank_chunks_tfidf(query_tokens, chunk_ids, chunks, inverted_index):
    ranked_results = []
    total_chunks = len(chunks)

    for chunk_id in chunk_ids:
        chunk = chunks[chunk_id]
        token_counts = Counter(chunk.get("tokens", []))
        score = 0.0

        for token in query_tokens:
            tf = token_counts.get(token, 0)

            if tf > 0:
                df = len(inverted_index.get(token, []))
                idf = math.log((total_chunks + 1) / (df + 1)) + 1
                score += tf * idf

        ranked_results.append({
            "chunk_id": chunk_id,
            "score": round(score, 4),
            "filename": chunk["filename"],
            "page_number": chunk["page_number"],
            "text": chunk["text"]
        })

    ranked_results.sort(key=lambda x: x["score"], reverse=True)
    return ranked_results