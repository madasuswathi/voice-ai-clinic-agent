def process_user_request(text):

    text = text.lower()

    if "book" in text:
        return "book"

    elif "cancel" in text:
        return "cancel"

    elif "reschedule" in text:
        return "reschedule"

    else:
        return "unknown"