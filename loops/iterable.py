orders = ["chicken 65", "carrot 65", "Manchurian"]

for order in orders:
  print(f"order: {order}")
  
# Enumerate - returns a list of tuples containing the index position and the element for each element of the iterable
for idx, order in enumerate(orders, start=1):
  print(f"order no {idx}: {order}")

print(list(enumerate([1,2])))