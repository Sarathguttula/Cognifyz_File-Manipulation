def count_words_in_file(filename):
    word_counts = {}
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            words = line.lower().split()
            for word in words:
                word = ''.join(char for char in word if char.isalnum())
                if word:
                    word_counts[word] = word_counts.get(word, 0) + 1
    for word in sorted(word_counts):
        print(f"{word}: {word_counts[word]}")

if __name__ == "__main__":
    filename = input("Enter the filename to read: ")
    count_words_in_file(filename)