card = (" Maya", "25", "New York")


print("student : maya")

print("name:", card[0], "| age:", card[1], "| city:", card[2])
print("subject lists:")


monday_list = set(["maths", "english", "science"])
tuesday_list = set(["history", "english", "art"])

monday_set = (monday_list)
tuesday_set = (tuesday_list)

print("monday subjects:", sorted(monday_set))
print("tuesday subjects:", sorted(tuesday_set))

print("shared subjects:", sorted(monday_set.intersection(tuesday_set)))

print("Monday", len(monday_list), "| Tuesday", len(tuesday_list))   

