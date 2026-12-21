# input() asks the user to type something

name = input("What is your name?: ")
age = int(input("What is your age?: "))  # input() gives text, so convert it to int

print("Hello", name + "!")
print("Next year you will be", age + 1, "years old.")

if age >= 100:
    print("ano to joke time, patay ka na e")
