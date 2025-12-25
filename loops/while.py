temperature = 40

while temperature < 100:
  temperature = temperature + 15
  print(f"Temp = {temperature}")

flavours = ["Vanilla" , "Strawberry", "Chocolate"]
in_stock = [True, False, True]

for flavour, is_in_stock in zip(flavours, in_stock):
  if not in_stock:
    continue
  else:
    print(f"flavour = {flavour}, In Stock ? = {is_in_stock}")

for flavour,is_in_stock in zip(flavours, in_stock):
  if False:
    break
else:
  # runs only if the loop finishes normally (i.e., no break)
  print(f"Out of loop")