name = "Pratik Rout"
company = "Autodesk"
print(f"My name is : {name} and I work at {company}")

print(f"Reverse String: {name[::-1]}")

label_text = "¶%⁍⁂⁛‼°Testing"
encoded_label = label_text.encode("utf-8")
print(encoded_label)
decoded_label = encoded_label.decode("utf-8")
print(decoded_label)