lazy import json
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import FileResponse
app = FastAPI()

class MenuItem(BaseModel):
    name: str
    price: int

@app.get("/web")
def open_web():
    return FileResponse("index.html")

def load_menu():
    try:
        with open("menu.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"coke": 2, "pepsi": 2, "water": 1}
    
def save_menu(menu_data):
    with open("menu.json", "w") as file:
        json.dump(menu_data, file, indent=4)

menu = load_menu()

@app.post("/menu")
def add_menu_item(item: MenuItem):
    menu[item.name] = item.price
    save_menu(menu)
    return {"message": f"Added {item.name}!", "menu": menu}

@app.get("/")
def home():
    return {"message": "Hello from my first API", "creator": "yuu"}

@app.get("/hero")
def get_hero():
    return {"name": "Spider-Man", "hp": 100, "power": "wall-crawling"}

@app.get("/greet/{name}")
def greet_user(name: str):
    return {"message": f"hello, {name}!"}

@app.get("/add/{a}/{b}")
def api_add_number(a:int, b:int):
    return {"a": a, "b": b, "sum": a + b}

@app.get("/menu/{item}")
def check_price(item: str):
    if item in menu: return {"item": item, "price": menu[item]}
    else:
        return {"error": "Item not found"}
    
@app.get("/menu")
def get_all_menu():
    return menu

@app.put("/menu/{item}")
def update_price(item: str, new_price: int):
    if item in menu:
        menu[item] = new_price
        save_menu(menu)
        return {"message": f"Updated {item} price to {new_price}", "menu": menu}
    return {"error": "Item not found"}

@app.delete("/menu/{item}")
def delete_item(item: str):
    if item in menu:
        del menu[item]
        save_menu(menu)
        return {"message": f"Deleted {item}!", "menu": menu}
    return {"error": "Item not found"}