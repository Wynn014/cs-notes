# A function is a reusable block of code

def happy_birthday(name, age):
    print("Happy Birthday to", name + "!")
    print("You are", age, "years old!")

happy_birthday("Wynn", 19)
happy_birthday("Bro", 21)

# return sends a value back to wherever the function was called
def square(length):
    return length * length

area = square(5)
print("Area:", area, "cm^2")
