import sys
class Car:
  def __init__(self, model : str, year: int):
    self.model = model
    self.year = year

  def display_info(self):
    print(f"Car Model: {self.model}, Year: {self.year}")
    
  def run(self):
    print(f"Car: {self.model} is running!")
    
print(sys.version)