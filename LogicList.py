def find_max(numbers):
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest

numbers = [5, 3, 8, 1, 4]
print(find_max(numbers))