from textblob import TextBlob

def analyze_sentiment(text):
    """
    Analyzes the sentiment of the input text and categorizes it.
    Returns 'Neutral', 'Warning', or 'Severe'.
    """
    if not text:
        return 'Neutral'

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    # Simple keyword check for severe cases (can be expanded)
    severe_keywords = ['kill', 'suicide', 'harm myself', 'end my life', 'die']
    text_lower = text.lower()
    for keyword in severe_keywords:
        if keyword in text_lower:
            return 'Severe'

    # Polarity-based classification
    if polarity < -0.3: # More negative
        return 'Severe'
    elif polarity < 0: # Slightly negative
        return 'Warning'
    else: # Neutral or positive (treat positive as neutral in this context)
        return 'Neutral'

# Example usage:
if __name__ == '__main__':
    print(f"'I feel okay.' -> {analyze_sentiment('I feel okay.')}")
    print(f"'This is a bit annoying.' -> {analyze_sentiment('This is a bit annoying.')}")
    print(f"'I hate this person, they are terrible.' -> {analyze_sentiment('I hate this person, they are terrible.')}")
    print(f"'I want to kill myself because of this.' -> {analyze_sentiment('I want to kill myself because of this.')}")
    print(f"'This is just a report.' -> {analyze_sentiment('This is just a report.')}")
