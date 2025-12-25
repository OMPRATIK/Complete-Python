# tuples are immutable - ordered, indexed, and immutable collection of values.
watch_collection = ("Casio Duro", "MWA-200h", "Invicta pro diver", "Casio Duro")
print(watch_collection)
watch1, watch2, watch3, watch4 = watch_collection
# Membership Testing
print(watch1 in watch_collection)
print(f"watch1: {watch1}, watch2: {watch2}, watch3: {watch3},")

# Swap variables
num1, num2 = 10, 11
print(f"num1 : {num1} and num2 : {num2}")
num1, num2 = num2, num1
print(f"num1 : {num1} and num2 : {num2}")
