#This program checks if the age entered by the user is between 10 and 20

age = int(input("Please enter your age: "))
if age <= 20 and age >=10:
    print("You can enrol in this class!")
elif age < 10:
    print("You are too young to enrol in this class.")
elif age > 20:
    print("You cannot enrol in this class.")

