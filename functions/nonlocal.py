food = "Bun Maska"

def update_order():
  food = "Apple"
  def update():
    global food # access the global variable
    # nonlocal food - access the local 
    food = "Chicken"
  update()
  return food

print(update_order())
print(food)
