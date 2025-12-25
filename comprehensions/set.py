unique_name = {"Pratik", "Om", "Om", "Som"}

new_unique_name = {name for name in  unique_name if name == "Om"}

print(new_unique_name)

recipes : dict[str, list[str]] = {
  "Butter Chicken" : ["Chicken", "Butter"],
  "Chicken Tandoori": ["Chicken", "Spices"],
  "Tomato Soup": ["Soup"],
  "Palak Paneer": ["Palak", "Paneer"]
}

non_veg = ["Chicken"]

veg_menu = {recipe for recipe in recipes.values() for recipe in non_veg}
print(veg_menu)