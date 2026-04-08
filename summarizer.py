def summarize_text(text):
    words = text.split()
    return " ".join(words[:20]) + "..."