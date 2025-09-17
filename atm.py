balance = 500

print("Welcome to the ATM")
print("Your balance is:", balance)

amount = int(input("Enter amount to deposit: "))
balance = balance + amount
print("Your new balance is:", balance)

amount = int(input("Enter amount to withdraw: "))
if amount <= balance:
    balance = balance - amount
    print("Your new balance is:", balance)
else:
    print("Not enough money!")

print("Goodbye!")
