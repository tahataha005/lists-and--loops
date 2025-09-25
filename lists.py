# color1 = input("Enter color 1: ")
# color2 = input("Enter color 2: ")
# color3 = input("Enter color 3: ")

# arrays => in python lists

# colors = ["green", "pink", "blue"]

# length = len(colors)
# maxIndex = length - 1

# print(colors[maxIndex])

# Better way
# print(colors[length - 1])

# name = input("Enter your name: ")

# print(len(name))

colors = []
numbers = []

temp = input("Enter color: ")

colors.append(temp)

temp = input("Enter another color: ")

colors.insert(10, temp)

print(colors)

# values
colors.remove("Blue")

# last item
popped = colors.pop()

# indexes
colors.pop(2)