import string


def word_count(text):
    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, "")

    words = text.split()

    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


if __name__ == "__main__":
    sample_text = "Hello, hello Python! Python is fun."
    print(word_count(sample_text))
