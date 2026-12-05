# Write your solution here
wage=float(input("Hourly wage:"))
work=int(input("Hours worked:"))
day=input("Day of the week:")
if day=="Sunday":
    print("Daily wages:",wage*work*2,"euros")
else:
    print("Daily wages:",wage*work,"euros")