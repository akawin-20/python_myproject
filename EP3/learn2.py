note = input("Write a note.: ")

with open("diary.txt", "a") as file:
    file.write(note + "\n")

with open("diary.txt", "r") as file:
    content = file.read()
    print("Your diary entries:")
    print(content)
    
