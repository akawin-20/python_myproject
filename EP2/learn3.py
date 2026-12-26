contrat = {
            "John": "123456789",
            "Jane Smith": "987654321",
            "Alice Johnson": "555555555"
}


search = input("Enter the name to search for: ")

if search in contrat:
    print(f"Found: {search} - {contrat[search]}")
else:
    print(f"{search} not found.")