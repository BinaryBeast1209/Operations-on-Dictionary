data = {}

data = {1: "apple", 2: "ball"}

data = {"username": "John", 5: [2, 4, 3]}

data = {"name": "Jack", "age": 26}

print(data["name"])
print(data.get("age"))

data.update({"age": 27})
print(data)

data["address"] = "Downtown"
print(data)

data.pop("age")
print(data)

print("Address :", data.get("address"))

data = dict()
print(data)
