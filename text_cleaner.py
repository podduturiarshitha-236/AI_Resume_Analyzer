import re

def clean_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove special characters except + and #
    text = re.sub(r"[^a-zA-Z0-9+# ]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()