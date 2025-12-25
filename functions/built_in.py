def add_num(*nums: int) -> int:
  """Returns sum of all the numbers"""
  return sum(nums)


print(add_num(1, 2, 3))

# Dunder methods - They are also called magic methods or special methods.
# They let your objects interact with Python’s built-in syntax and operators.
print(add_num.__doc__)
print(add_num.__name__)