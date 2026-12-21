# if / elif / else lets your program make decisions

age = int(input("Enter your age: "))

if age >= 100:
    print("Too old!")
elif age >= 18:
    print("Welcome to the site!")
elif age < 0:
    print("Di ka pa pinanganak pre")
else:
    print("Cannot enter site")
