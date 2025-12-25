# Built-in
print("It's a built in function")

# Global scope
order_state = "Completed"

num_order : int = 11
def serve_order(order: str):
  # local scope
  num_order : int = 10
  def print_order():
    # enclosing scope - Variables in an outer function, used by an inner function
    print(f"{num_order} of {order} served") # enclosing scope
  print_order()

serve_order("Idli")
print(num_order)

