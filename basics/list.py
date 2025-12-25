# lists are mutable 

ingredients = ["Water", "Butter Milk", "Apple"]
print(ingredients)

ingredients.append("Protein Powder")
print(ingredients)

new_ingredients = ["Mineral Water", "Lassi", "Custard Apple"]

ingredients.extend(new_ingredients)
print(ingredients)

# Add at position i
ingredients.insert(2, "Eggs")
print(ingredients)

# Remove last element
last_ingredient = ingredients.pop()
print(last_ingredient)

# Reverse List
ingredients.reverse()
print(ingredients)

# Sort List
ingredients.sort()
print(ingredients)

# get maximum value
num_list = list([1, 10, 2, 98, 0.1])
print(max(num_list))

# operator overloading
print(ingredients + ingredients)
print(ingredients)

multiple_ingredients = ingredients * 2
print(multiple_ingredients)
print(ingredients)

# Byte Array
byte_array = bytearray(b"Apple")
new_byte_array = byte_array.replace(b"A", b"B")
print(new_byte_array)