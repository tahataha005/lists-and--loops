# x += y ====> x = x + y

# grades = [85, 47, 95, 64, 88, 78]

# sum = 0

# sum += grades[0] # first => 0
# sum += grades[1]
# sum += grades[2]
# sum += grades[3]
# sum += grades[4] # last => 5 -1 => length - 1


# <===== FOR LOOPS =====>
# sum = 0

# FIRST TYPE
# for i in range(0, len(grades)):
#   sum += grades[i]

# SECOND TYPE
# for num in grades:
#   sum += num

# print(sum)


# <==== WHILE LOOPS ====>
# tries = 3
# password = input("Password: ");

# while password != "admin123" and tries != 1:
#   tries -= 1
#   print("INVALID PASSWORD. TRY AGAIN", str(tries) + " left")
#   password = input("Password: ")

grades = []

newGrade = int(input("Enter grade, or -1 to end: "))

while newGrade != -1:
  grades.append(newGrade)
  newGrade = int(input("Enter grade, or -1 to end: "))

sum = 0
for num in grades:
  sum += num

avg = sum / len(grades)

print("Average:", avg)
print("Program ended")







