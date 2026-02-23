income = float(input("Enter income amount: "))
expense = float(input("enter expense amount: "))
# Step 2: Store data in file
file = open("finance.txt", "a")
file.write(str(income) +","+ str(expense)+"\n")
file.close()
# Step 3: Read data and calculate totals
total_income = 0
total_expense = 0

file = open("finance.txt", "r")

for line in file:
    data = line.strip().split(",") #data=[100000, 80000]
    total_income += float(data[0])
    total_expense += float(data[1])

file.close()

# Step 4: Calculate balance
balance = total_income - total_expense
# Step 5: Display results
print("\nFinancial Summary")
print("Total Income: ", total_income)
print("Total Expense: ",total_expense)
print("Balance: ",balance)


