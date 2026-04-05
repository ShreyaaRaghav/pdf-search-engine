from fastapi import APIRouter, Query
import json
import os
from app.services.preprocess import tokenize, fuzzy_match_token
from app.services.ranker import rank_chunks_tfidf
from app.services.snippet import generate_snippet

router = APIRouter()

INDEX_FILE = "app/storage/index_data.json"

@router.get("/")
def search_pdf(q: str = Query(...)):
    if not os.path.exists(INDEX_FILE):
        return {"error": "No indexed PDFs found"}

    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    chunks = data["all_chunks"]
    inverted_index = data["inverted_index"]

    vocabulary = list(inverted_index.keys())
    query_upper = q.upper()

    # -------- BOOLEAN QUERY HANDLING --------
    if " AND " in query_upper:
        parts = q.split(" AND ")
        operator = "AND"
    elif " OR " in query_upper:
        parts = q.split(" OR ")
        operator = "OR"
    else:
        parts = [q]
        operator = "OR"

    token_groups = []
    fuzzy_map = {}

    for part in parts:
        tokens = tokenize(part)
        corrected_tokens = []

        for token in tokens:
            corrected = fuzzy_match_token(token, vocabulary)
            corrected_tokens.append(corrected)

            if corrected != token:
                fuzzy_map[token] = corrected

        token_groups.append(corrected_tokens)

    matched_chunk_ids = set()

    if operator == "AND":
        result_sets = []

        for group in token_groups:
            group_matches = set()

            for token in group:
                if token in inverted_index:
                    group_matches.update(inverted_index[token])

            if group_matches:
                result_sets.append(group_matches)

        if result_sets:
            matched_chunk_ids = set.intersection(*result_sets)

    elif operator == "OR":
        for group in token_groups:
            for token in group:
                if token in inverted_index:
                    matched_chunk_ids.update(inverted_index[token])

    # Flatten tokens
    query_tokens = []
    for group in token_groups:
        query_tokens.extend(group)

    # -------- TF-IDF RANKING --------
    ranked_results = rank_chunks_tfidf(query_tokens, matched_chunk_ids, chunks, inverted_index)

    # -------- SNIPPETS --------
    final_results = []
    for result in ranked_results[:10]:
        final_results.append({
            "filename": result["filename"],
            "page_number": result["page_number"],
            "score": result["score"],
            "snippet": generate_snippet(result["text"], query_tokens),
            "full_text": result["text"]
        })

    return {
        "query": q,
        "operator": operator,
        "corrected_tokens": query_tokens,
        "fuzzy_corrections": fuzzy_map,
        "documents_indexed": len(data["documents"]),
        "results_found": len(ranked_results),
        "results": final_results
    }