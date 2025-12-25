def pure_function(num: int):
  return num * 2

total_sum = 0
def impure_function(num: int):
  global total_sum
  total_sum += num

def recursive_function(num: int) -> int:
  if num == 0:
    return 0
  return recursive_function(num - 1) + num

print(recursive_function(5))

# lambda / Anonymous function
food_list = ["Apple", "Samosa", "Salad"]

healthy_food_list = list(filter(lambda food: food != "Samosa", food_list))
print(healthy_food_list)