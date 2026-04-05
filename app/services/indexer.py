def build_inverted_index(chunks):
    inverted_index = {}

    for i, chunk in enumerate(chunks):
        tokens = chunk.get("tokens", [])

        for token in tokens:
            if token not in inverted_index:
                inverted_index[token] = []

            if i not in inverted_index[token]:
                inverted_index[token].append(i)

    return inverted_index