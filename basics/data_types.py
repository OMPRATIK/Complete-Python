import sys

num1 = 10
num2 = 12
print(f"Sum of num1 and num2 is {num1 + num2}")

total = 21
total_servings = 10
print(f"Per Serving: {total // total_servings}")
print(f"Left {total % total_servings}")

num_of_watches_i_want = 1_00_000

am_i_retarded = True
am_i_smart = False

# Logical or and Logical not
print(f"Logical OR : {am_i_retarded or am_i_smart}")
print(f"Logical AND : {am_i_retarded and am_i_smart}")

# Up-casting
print(am_i_retarded + am_i_smart)

# Type Conversion
print(bool(0))

ideal_temp = 95.5
current_temp = 95.49
print(f"Difference temp {ideal_temp - current_temp}")
print(sys.float_info)