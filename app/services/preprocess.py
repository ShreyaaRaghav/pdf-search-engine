import re
from rapidfuzz import process, fuzz

STOPWORDS = {
    "the", "is", "in", "at", "of", "a", "an", "and", "or", "to", "for", "on",
    "with", "as", "by", "that", "this", "it", "from", "be", "are", "was", "were",
    "has", "have", "had", "he", "she", "they", "them", "his", "her", "their",
    "you", "your", "we", "our", "i", "me", "my", "but", "if", "then", "so"
}

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def tokenize(text):
    cleaned = clean_text(text)
    words = cleaned.split()
    return [word for word in words if word not in STOPWORDS]

def split_into_chunks(pages, filename):
    chunks = []

    for page in pages:
        paragraphs = page["text"].split("\n\n")

        for para in paragraphs:
            para = para.strip()

            if len(para) > 30:
                chunks.append({
                    "filename": filename,
                    "page_number": page["page_number"],
                    "text": para,
                    "clean_text": clean_text(para),
                    "tokens": tokenize(para)
                })

    return chunks

def fuzzy_match_token(token, vocabulary, threshold=80):
    if token in vocabulary:
        return token

    match = process.extractOne(token, vocabulary, scorer=fuzz.ratio)

    if match:
        best_match, score, _ = match
        if score >= threshold:
            return best_match

    return token