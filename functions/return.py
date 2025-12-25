def returnsNone():
  pass

print(returnsNone())

def returnsSingleValue():
  return 230

print(returnsSingleValue())

def returnsMultipleValue():
  return 100, 20, 30

first, second, _ = returnsMultipleValue()
print(first, second)