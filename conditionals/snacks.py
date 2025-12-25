snack = input("Please enter your snack: ").lower()

if snack in {"samosa", "chat", "samosa"}:
  print("Unhealthy")
elif snack == "moong":
  print("Healthy")

match snack:
  case "samosa":
    print("Unhealthy")
  case "moong":
    print("Healthy")
  case _:
    print("Default")