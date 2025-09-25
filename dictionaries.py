# name = "Taha"
# age = 10
# verified = True


# BAD
# oldUser = [10, True, "Taha"]

# newUser = ["Nabiha", 18, False]

# print(oldUser[0], newUser[0])

oldUser = {
  "name": "Taha",
  "age": 10,
  "verified": True,
}

newUser = {
  "verified": False,
  "name": "Nabiha",
  "age": 18,
  "graduated": True
}

oldUser["name"]
newUser["name"]

newUser.pop("age")

print(newUser)

newUser["graduated"] = False

print(newUser)