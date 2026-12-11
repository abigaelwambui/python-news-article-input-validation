
#Count specific words
def count_specific_word(string, str):
    count = 0
    for word in string.split():
        if word.lower() == str.lower():
            count += 1

    return count

#identifying the most common word
def identify_most_common_word(str):
    counts ={}
    for word in str.split():
        if word in counts:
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

# print(count_specific_word("I am a student with another student. I love bananas and bananas love me. She want to continue being a student with the other student", "student"))
