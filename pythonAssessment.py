
#Count specific words
def count_specific_word(string, str):
    count = 0
    for word in string.split():
        if word.lower() == str.lower():
            count += 1

    return count

#identifying the most common word
