# ============================================
# LEVEL 1 — BASIC FOR LOOP
# ============================================
# 1. Number Printing 
# • Take a number from the user. 
# • Use a for loop to print all numbers from 1 up to that number. 
# • If the number is zero or negative, display an appropriate message.
# --------------------------------------------

# num = int (input ("enter a number :"))

# for i in range (-10, num +1):
#     print(i)
#     if i >0:
#         print ("positive")
#     elif i <0:
#         print("negative")
#     else:
#         print("zero")

# ----------------------------------------
# take a number from user and check it is prime or composite
# ----------------------------------------

# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Composite Number")
            
#     else:
#         print("Prime Number")

# else:
#     print("Neither Prime nor Composite")

# ------------------------------------------------
# OR
# ------------------------------------------------

# num = int(input("Enter a number: "))

# count = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         count += 1

# if num > 1:
#     if count == 2:
#         print("Prime Number")
#     else:
#         print("Composite Number")
# else:
#     print("Neither Prime nor Composite")

# ================================================

# 2. Even and Odd Checker 
# • Ask the user to enter 10 numbers, one at a time. 
# • Use a for loop to check each number.
# • If the number is even, print “Even”; otherwise, print “Odd”.

# ------------------------------------------------

# for i in range (1,11):
#     num = int(input("enter num :"))
    
#     if num % 2==0:
#         print("even =",num)
#     else:
#         print("odd =",num)

# ----------------------------------------------------
# 3. Student Marks 
# • Take marks for 5 subjects as input. 
# • Check each subject’s marks. 
# • If marks are 40 or above, display “Pass”; otherwise, display “Fail”.
# -----------------------------------------------------

# for i in range (1,6):
#     marks= int(input("enter a number :"))
#     if marks >=40:
#         print ("Pass")
#     else:
#         print("Fail")

# -----------------------------------------------------
# 4. Multiplication Table 
# • Take a number from the user. 
# • Use a for loop to print its multiplication table from 1 to 10. 
# • If the number is negative, display an invalid-number message.
# -----------------------------------------------------

# num = int(input("enter number:"))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

# -----------------------------------------------------
# 5. Daily Temperature 
# • Take the temperature for 7 days as input. 
# • Classify each temperature: 
# • Below 15 → Cold; 15–30 → Normal; Above 30 → Hot. 
# • Display the category for each day.
# -----------------------------------------------------

# for i in range (1,7):
#     temp = int (input("enter temperature:"))
#     if temp <15:
#         print("cold")
#     elif 15<=temp>=30:
#         print ("normal")
#     else:
#         print("hot")


# ======================================================
# LEVEL 2 — MODERATE
# ======================================================

# 6. Electricity Consumption Category 
# • Take electricity units for 5 customers as input. 
# • Classify each customer’s consumption: 
# • 100 or less → Low Consumption; 101–300 → Medium Consumption; Above 300 → High Consumption. 
# • Display the category for each customer
# -----------------------------------------------------

# for i in range(1, 6):
#     units = int(input("Enter units: "))

#     if units <= 100:
#         print("Low consumption")

#     elif 101 <= units <= 300:
#         print("Medium consumption")

#     else:
#         print("High consumption")


# -----------------------------------------------------
# 7. Employee Attendance
# • Take the attendance percentage of 7 employees.
# • Classify each employee: 
# • 90% or above → Excellent; 75–89% → Good; Below 75% → Poor.
# • Display the result for each employee.
# -----------------------------------------------------

# for i in range (1,8):
#     attendance = int (input("enter attendance percentage:"))
#     if attendance >=90:
#         print("Excellent")
        
#     elif 75<=attendance>=89:
#         print("Good")
    
#     else:
#         print("Poor")

# -----------------------------------------------------
# 8. Shopping Discount •
# Take the shopping amount for 5 customers. •
# Apply the discount: • 10,000 or above → 20% discount;
# 5,000 or above → 10% discount; Otherwise → No discount. •
# Display the discount amount and final amount for each customer.
# -----------------------------------------------------

# for i in range(1, 6):
#     amount = int(input("Enter amount: "))

#     if amount >= 10000:
#         discount = amount * 20 / 100

#     elif amount >= 5000:
#         discount = amount * 10 / 100

#     else:
#         discount = 0
#         print("No discount")

#     final_amount = amount - discount

#     print("Discount =", discount)
#     print("Final Amount =", final_amount)

# -----------------------------------------------------
# 9. ATM Transaction 
# • Ask the user to enter 5 withdrawal amounts, one at a time. 
# • Check each transaction: the amount must be positive and must be a multiple of 500. 
# • If valid, display “Transaction Accepted”; otherwise, display the appropriate error message.
# -----------------------------------------------------



