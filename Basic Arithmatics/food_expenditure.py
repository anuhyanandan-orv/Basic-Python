# Write your solution here
eat=int(input("How many times a week do you eat at the student cafeteria?"))
price=float(input("The price of a typical student lunch?"))
money=float(input("How much money do you spend on groceries in a week?"))
print("Average food expenditure:")
print("Daily:",(eat*price+money)/7,"euros")
print("Weekly:",eat*price+money,"euros")