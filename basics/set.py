# unordered, mutable collection of unique elements

watch_collection1 = {"casio duro", "gshock g5600"}
watch_collection2 = {"casio duro", "casioak"}

watch_collection_union = watch_collection1 | watch_collection2
watch_collection_intersection = watch_collection1 & watch_collection2

only_in_collection1 = watch_collection1 - watch_collection2
print(f"union: {watch_collection_union}")
print(f"intersection: {watch_collection_intersection}")
print(f"only in one collection: {only_in_collection1}")

print(f"does casio duro in watch_collection1: {"casio duro" in watch_collection1}")

