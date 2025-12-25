# [expression for variable in iterable if condition]

menu = ["Apple", "Omelette", "Bhurji", "Bread & Butter"]

# list comprehension
egg_item = [item for item in menu if item in ("Bhurji", "Omelette")]

print(egg_item)