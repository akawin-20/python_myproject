def count_words(input_string):
    words = input_string.split()
    count = {}

    for word in words:
        if word in count:
            count[word] += 1
        else:
            count[word] = 1

    return count

print(count_words("Hello World Hello"))