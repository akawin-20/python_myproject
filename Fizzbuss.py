for i in range(1, 21):
    number_one = i
    number_two = i
    
    if number_one % 3 == 0 and number_two % 5 == 0:
        print("FizzBuzz")
    elif number_one % 3 == 0:
        print("Fizz")
    elif number_two % 5 == 0:
        print("Buzz")
    else:
        print(i)