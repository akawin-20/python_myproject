tasks = []

for i in range(3):
    add_task = input(f"Enter task {i + 1}: ")
    tasks.append(add_task)

print("Your tasks:")
for task in tasks:
    print(f"- {task}")