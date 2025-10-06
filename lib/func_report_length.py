def report_length(word):
    length = len(str(word))
    if length > 1:
        return f"This string was {length} characters long."
    else:
        return f"This string was {length} character long."

# report_length(5)