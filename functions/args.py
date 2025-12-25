def make_order(ingredient: str, quantity: int = 1):
  print(f"{quantity} of {ingredient}")

# positional
make_order("Sugar", 2)

# keyword
make_order(quantity=2, ingredient="Tea")

# args & kwargs
def make_special_order(*ingredients : str, **extras : str):
  print(f"ingredients = {ingredients}")
  print(f"Extras = {extras}")

make_special_order("apple", sweetner="jaggery")