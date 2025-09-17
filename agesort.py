age = int(input("Enter your age: "))

if 0 <= age <= 12:
    print("You are a kid.")
elif 13 <= age <= 19:
    print("You are a teen.")
elif 20 <= age <= 35:
    print("You are a youth.")
elif 36 <= age <= 59:
    print("You are an adult.")
elif 60 <= age <= 90:
    print("You are a senior.")
else:
    print ("You are old")