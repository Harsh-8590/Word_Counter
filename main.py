# Word Counter

import string
from collections import Counter

STOP_WORDS = {"the", "is", "a", "an", "and", "of", "to", "in", "it"}


def get_words():
    
    text = input("Enter a paragraph: ").lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.split()


def count_words(words):
    word_counts = {}
    for word in words:
        if word not in STOP_WORDS:
            if word in word_counts:
                word_counts[word] += 1
            else:
                word_counts[word] = 1
    return word_counts


def count_words_with_counter(words):
    filtered = [word for word in words if word not in STOP_WORDS]
    return Counter(filtered)


def get_top_words(word_counts, n=5):
    return sorted(word_counts.items(), key=lambda item: item[1], reverse=True)[:n]


def print_top_words(top_words):
    print("\nTop 5 Most Repeated Words:")
    for word, freq in top_words:
        print(f"{word} : {freq}")


def main():
    words = get_words()

    if not words:
        print("You didn't enter any text. Please try again.")
        return

    word_counts = count_words(words)

    if not word_counts:
        print("No countable words found (only stop words were entered).")
        return

    top_words = get_top_words(word_counts)
    print_top_words(top_words)


if __name__ == "__main__":
    main()
