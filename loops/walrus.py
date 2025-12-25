value = 13


# lets you assign a value to a variable as part of an expression
if (remainder := value % 3):
  print(f"{value} not divisible. And remainder is {remainder}")

if (age := int(input())) < 18:
  print(f"You are underage. AGE = {age}")