memory_store = []


def remember(text):
    memory_store.append(text)


def recall():
    if not memory_store:
        return "I don't remember anything yet."

    return "\n".join(memory_store)