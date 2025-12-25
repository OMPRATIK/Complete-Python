# Immutable
var = 10
print(f"Initial value:{var}")

var = 12
print(f"value changed:{var}")

print(f"Id of 10: {id(10)}")
print(f"Id of 12: {id(12)}")

# Mutable
watches : set[str] = set()
print("Initial watch collection")
print(f"Id of watch collection: {id(watches)}")

watches.add("Casio Duro")
print(f"Id of watch collection: {id(watches)}")
watches.add("DWC Devanagari")
print(f"Id of watch collection: {id(watches)}")
print(watches)

