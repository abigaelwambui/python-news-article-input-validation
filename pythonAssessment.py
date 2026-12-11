import re

#Count specific words
def count_specific_word(string, str):
    count = 0
    # for word in string.split():
    #     if word.lower().strip(".,!?;:") == str.lower():
    #         count += 1

    words = string.split()
    index = 0
    while index < len(words):
        if words[index].lower().strip(".,!?;:") == str.lower():
            count += 1
        index += 1

    return count

# print(count_specific_word("apple apple banana", "apple"))

#identifying the most common word
def identify_most_common_word(str):
    counts ={}
    for word in str.split():
        if word.lower().strip(".,!?;:") in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    most_common = None
    highest_count = 0

    for word, count in counts.items():
        if count > highest_count:
            highest_count = count
            most_common = word
    return most_common

#calculate the average word count
def calculate_average_word_length(str):
    if len(str) > 0:
        words = str.split()
        word_count = len(words)

        total_length = 0
        for word in words:
            clean_word = re.sub(r'[^a-zA-Z0-9\s]', '', word)
            total_length += len(clean_word)

        average_len = float(total_length / word_count)

    else:
        average_len = 0

    return average_len

#count number of paragraphs
def count_paragraphs(str):
    if len(str) == 0:
        return 1

    paragraphs = str.split("\n\n")

    return len(paragraphs)

#count number of sentences
def count_sentences(str):
    if len(str) == 0:
        return 1

    sentences = []

    for sentence in re.split(r'[.?]', str):
        if sentence.strip():
            sentences.append(sentence)

    return len(sentences)

# print(count_paragraphs("This is a test.\n\nThis is only a test."))
# print(count_paragraphs("apple apple banana\n\nbanana banana\n\nbanana"))
# print(count_paragraphs(""))



