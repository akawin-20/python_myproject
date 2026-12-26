menu = {
    "Coke": 2,
    "Pepsi": 2,
    "Water": 1,
}

total = 0

while True:
    print(f"Menu: {menu}")
    item = input("Buy item (or 'done' to pay): ")
    
    if item == "done":
        break
    
    if item in menu:
        total += menu[item]
        print(f"Added {item} to your order. Total: ${total}")
    else:
        print("Item not found in menu. Please choose from the menu.")
        
print(f"Your total is: ${total}. Thank you for your purchase!")