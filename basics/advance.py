from typing import NamedTuple

class profile(NamedTuple):
  name:str
  age:int
  
profile1:  profile = profile("Pratik", 21)
print(profile1)