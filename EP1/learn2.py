age = int(input("Enter your age: "))

if age >= 18:
    print("Access granted! You are an adult.")
elif age >= 13:
    print("Teen access! Some features may be limited.")
else:
    print("Sorry, you are too young for this app.")