menu = {
  "Butter Chicken" : 400,
  "Naan":60,
  "Lemon Tea" : 200
} 

veg_item = {item: f"${price}" for item, price in menu.items() if item != "Butter Chicken"}

print(veg_item)