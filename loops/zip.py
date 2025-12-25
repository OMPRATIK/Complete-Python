names = ["Pratik", "Om", "Som"]
bills = [100, 200, 2000]

print(list(zip(names, bills)))

for name, amount in zip(names, bills):
  print(f"name={name} & bill=${amount}")