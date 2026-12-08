hero = {
    "name": "Леонард",
    "inventory": ["меч", "щит"]
}
hero["inventory"].append("зелье")

print("Предметы героя:")
for item in hero["inventory"]:
    print(item)

hero["inventory"].remove("щит")
print("Щит выброшен")