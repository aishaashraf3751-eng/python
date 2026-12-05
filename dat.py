pasta = ("pasta arrabiata", "italian", 20, "Medium")
burrito = ("veg burger", "mexican", 15, "Large")
all_recipes = (pasta, burrito)
print("recipe 1:", pasta)


print("name:", pasta[0], "level:", pasta[-1])
print("burrito time:", all_recipes[1][2], "minutes")
print("cuisine and minutes:", all_recipes[1][1:3])


print("pasta card:")
for detail in pasta:
    print(" -", detail)

pasta_list = ["tomato", "garlic", "chili", "pasta", "olive oil"]
burrito_items = ["beans", "rice", "tortilla", "cheese", "salsa"]
pasta_items = set(pasta_list)
print("pasta items:", len(pasta_items), sorted(pasta_items))

extra = input("Enter an extra ingredient for the pasta: ")
pasta_items.add(extra)
pasta_items.discard("chili")
pasta_items.discard("garlic")
print("updated pasta items:",  sorted(pasta_items))

every_item = pasta_items.union(burrito_items)
shared = pasta_items.intersection(burrito_items)
only_pasta = pasta_items.difference(burrito_items)
not_shared = pasta_items.symmetric_difference(burrito_items)
print("all items:", sorted(every_item))
print("shared items:", sorted(shared))
print("only pasta items:", sorted(only_pasta))
print("not shared items:", sorted(not_shared))

print("is garlic in pasta items?", "garlic" in pasta_items)
print("empty braces make a:" , type({}).__name__, "| set () makes a:", type(set()).__name__)
print("shared with an empty set:", pasta_items.intersection(set()))
