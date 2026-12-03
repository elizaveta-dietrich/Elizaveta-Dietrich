def count_letters(text):
    counts = {}
    for letter in text.lower():
        if letter.isalpha():
            counts[letter] = counts.get(letter, 0) + 1
    return counts


def calculate_frequency(counts):
    total = sum(counts.values())
    return {letter: count / total for letter, count in counts.items()}


if __name__ == "__main__":
    text = "Улица, дом и окно. У дома три окна."
    frequencies = calculate_frequency(count_letters(text))
    for letter, frequency in frequencies.items():
        print(f"{letter}: {frequency:.2f}")
