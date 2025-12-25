# key–value data structure used to store data in pair

profile_info: dict[str, int | str] = dict(name="Pratik", age=21, company="Adsk")

profile_info["last name"] = "Rout"

# fallback value
print(f"safe access: {profile_info.get("height", "5'8\"")}")
print(f"last name is {profile_info['last name']}")

print(f"name in dict: {"Rout" in profile_info.values()}")