
# PDF Search & Retrieval Engine using Inverted Index and TF-IDF

A full-stack **document search engine** that lets users upload PDFs, index their contents, and retrieve the most relevant results using **Inverted Indexing**, **Boolean Query Processing**, **TF-IDF Ranking**, **Fuzzy Matching**, and **Snippet-based Retrieval**.

This project is built to demonstrate strong **Data Structures & Algorithms**, **Information Retrieval**, and **Backend Engineering** concepts in a practical, portfolio-worthy system.

---

##  Overview

Traditional PDF viewers only support basic text matching. This project goes beyond simple `Ctrl + F` by building a mini **search engine pipeline** for PDF documents.

Users can:

- Upload one or more PDF documents
- Extract and preprocess document text
- Split documents into searchable chunks/paragraphs
- Build an **Inverted Index**
- Search using:
  - normal keyword queries
  - **Boolean queries** (`AND`, `OR`)
  - **fuzzy typo-tolerant queries**
- Retrieve ranked results using **TF-IDF**
- View relevant snippets
- Manage uploaded documents

This project can be extended further into a **GenAI / RAG-style document assistant**, but the current version intentionally focuses on a **deterministic, explainable retrieval engine**.

---

#  Features

## Core Features
-  Upload single or multiple PDF documents
-  Search across all uploaded PDFs
-  Inverted Index-based retrieval
-  Text preprocessing and tokenization
-  Chunk / paragraph-level indexing
-  TF-IDF ranking for relevance scoring
-  Fuzzy typo correction (e.g. `thorr` → `thor`)
-  Boolean query support:
  - `thor AND loki`
  - `thor OR odin`
-  Snippet generation for result previews
-  Multi-document indexing
-  List uploaded/indexed documents
-  Delete documents and rebuild index

## Frontend Features 
- Drag-and-drop PDF upload
- Search bar with query input
- Search result cards
- Snippet previews
- Document name + page number display
- Match highlighting
- Search history / recent queries (optional)
- Filter by document (optional)

---

# Tech Stack

## Backend
- **Python**
- **FastAPI**
- **PyMuPDF (fitz)** — PDF text extraction
- **RapidFuzz** — fuzzy matching
- **JSON** — lightweight persistent storage

## Frontend (planned / optional)
- **HTML / CSS / JavaScript**
- OR **React**
- OR **Streamlit** (for rapid prototyping)

## Concepts Used
- Inverted Index
- Tokenization
- Stopword Removal
- Boolean Retrieval
- TF-IDF Scoring
- Fuzzy String Matching
- Snippet Extraction
- Multi-document Search

---

#  Why This Project Matters

This project is intentionally built around **core search engine and retrieval logic**, rather than relying immediately on GenAI APIs.

It demonstrates:

- Strong **DSA application**
- Understanding of **search engine architecture**
- Ability to build **end-to-end backend systems**
- Explainable retrieval logic
- Practical use of **ranking and indexing algorithms**

This makes it a strong project for:

- **Internships**
- **Software Engineering roles**
- **Backend / Full-stack roles**
- **DSA / systems-focused resumes**
- **Academic mini projects**
- **Information Retrieval / Search-based demos**

---

#  System Architecture

## High-Level Pipeline

```text
User Uploads PDF(s)
        ↓
PDF Text Extraction
        ↓
Preprocessing
(lowercase, clean, tokenize, stopword removal)
        ↓
Chunking / Paragraph Splitting
        ↓
Inverted Index Construction
        ↓
Search Query Processing
(normal / AND / OR / fuzzy)
        ↓
TF-IDF Ranking
        ↓
Snippet Generation
        ↓
Search Results Returned
````

---

#  Project Structure

```text
pdf-search-engine/
│
├── app/
│   ├── main.py
│   │
│   ├── routes/
│   │   ├── upload.py
│   │   ├── search.py
│   │   └── documents.py
│   │
│   ├── services/
│   │   ├── pdf_parser.py
│   │   ├── preprocess.py
│   │   ├── indexer.py
│   │   ├── ranker.py
│   │   └── snippet.py
│   │
│   ├── models/
│   │   └── schemas.py   # optional
│   │
│   └── storage/
│       ├── uploads/
│       └── index_data.json
│
├── frontend/            # optional / planned
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

#  How It Works

## 1. PDF Upload

Users upload one or more PDF files through the API or frontend.

The backend:

* validates file type
* stores the PDF locally
* extracts text page-wise

---

## 2. Text Preprocessing

Extracted text is cleaned before indexing.

### Preprocessing steps:

* lowercasing
* punctuation removal
* whitespace normalization
* tokenization
* stopword removal

Example:

```text
Original: "Loki is the brother of Thor."
Processed Tokens: ["loki", "brother", "thor"]
```

---

## 3. Chunking

Instead of indexing the entire PDF as one huge block, the document is split into **paragraph-level chunks**.

Why this helps:

* more precise retrieval
* better snippets
* more relevant ranking
* easier page-level result display

---

## 4. Inverted Index

The system builds an **Inverted Index**:

```text
word → list of chunk IDs where it appears
```

Example:

```text
thor   → [0, 2, 5]
loki   → [0, 1, 4]
asgard → [2, 3]
```

## 5. Query Processing

The search engine supports:

### Keyword Search

```text
thor
```

### Multi-word Search

```text
thor brother
```

### Boolean Search

```text
thor AND loki
thor OR odin
```

### Fuzzy Search

```text
thorr
loky
asgarrd
```

This improves search robustness and usability.

---

## 6. Ranking with TF-IDF

Matched chunks are ranked using **TF-IDF**:

* **TF (Term Frequency)** → how often a query term appears in a chunk
* **IDF (Inverse Document Frequency)** → how rare / informative the term is across all chunks

This ensures:

* common words matter less
* meaningful words matter more
* better results appear first

---

## 7. Snippet Generation

Instead of returning entire paragraphs, the engine returns a **relevant snippet preview** around the matched query term.

Example:

```text
"...Loki, the brother of Thor, often deceived him..."
```

This makes results more readable and search-engine-like.

---

#  Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/pdf-search-engine.git
cd pdf-search-engine
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Backend

```bash
uvicorn app.main:app --reload
```

---

## 5. Open API Docs

Visit:

```text
http://127.0.0.1:8000/docs
```

This opens FastAPI Swagger UI for testing:

* upload
* search
* document listing
* delete

---

# `requirements.txt`

```txt
fastapi
uvicorn
python-multipart
pymupdf
rapidfuzz
```

---

#  Key Concepts Demonstrated

This project demonstrates understanding of:

* **Hash Maps / Dictionaries**
* **Lists / Posting Lists**
* **Text Processing**
* **Indexing Pipelines**
* **Search Engine Retrieval**
* **Ranking Algorithms**
* **Backend API Design**
* **Persistent Storage**
* **System Design Thinking**

---

# 🔮 Future Enhancements

Possible next upgrades:

## Search Improvements

* Phrase search (`"god of thunder"`)
* Match highlighting in snippets
* File-based filtering
* Advanced ranking improvements
* Search suggestions / autocomplete

## Product Improvements

* Better frontend UI
* User authentication
* Search history
* Pagination
* Cloud storage support

## GenAI / RAG Extensions

* Natural language question answering over PDFs
* Retrieval-Augmented Generation (RAG)
* LLM-based summaries
* Semantic vector search
* Hybrid search (keyword + embeddings)

---

# Academic Relevance

This project is highly relevant for topics such as:

* Data Structures
* Design and Analysis of Algorithms
* Information Retrieval
* Search Engines
* Natural Language Processing (basic pipeline)
* Backend Development
* Mini Project / Final Year Project foundations

---

# Contributing

Contributions, improvements, and feature suggestions are welcome.

If you'd like to improve this project:

* fork the repo
* create a feature branch
* commit changes
* open a pull request


#  Final Note

This project was built to show that strong engineering projects do **not** need to rely only on hype-heavy AI features.

A well-designed retrieval engine with:

* indexing
* ranking
* query logic
* fuzzy matching
* explainability

is already a seriously valuable system.

And if extended further, it can become a powerful **GenAI / RAG document assistant**.

```
```
