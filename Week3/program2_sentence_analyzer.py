# Program 2: Sentence Word Analyzer Function
# Returns word count, longest word, and frequency of each word.

import string


def analyze_sentence(sentence):
    """Analyze a sentence and return count, longest word, and frequencies."""
    cleaned = sentence.translate(str.maketrans("", "", string.punctuation))
    words = cleaned.lower().split()

    if not words:
        return 0, "", {}

    word_count = len(words)
    longest_word = max(words, key=len)

    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1

    return word_count, longest_word, word_freq


sentence = input("Enter a sentence: ").strip()
count, longest, frequencies = analyze_sentence(sentence)

if count == 0:
    print("No words found in the entered sentence.")
else:
    print("\nSentence Analysis")
    print("-" * 28)
    print(f"Total Words  : {count}")
    print(f"Longest Word : {longest} ({len(longest)} letters)")
    print("\nWord Frequency:")
    for word, freq in frequencies.items():
        print(f"  {word:<14} : {freq}")
