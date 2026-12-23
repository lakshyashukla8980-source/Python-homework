# Section A — Conditional Statements (3 × 5 = 15 marks)

# ------------------------------------------------------------------------------------

# 1. A shop gives discounts based on the total purchase amount. 
# Take the bill amount as input and calculate the final
# amount using these rules: 
# below ■1,000 — no discount; ■1,000 to ■2,999 — 5% discount; ■3,000 to ■4,999 —
# 10% discount; ■5,000 or above — 15% discount.
# Print the discount amount and final bill. (5 marks)

# ------------------------------------------------------------------------------------

# for i in range (1,10):
#     bill = int(input("enter amount of bill:"))
#     if bill < 1000:
#         discount = 0
#     elif 1000<=bill>=2999:
#         discount = bill*5/100
#     elif 3000<=bill>=4999:
#         discount = bill * 10/100
#     else:
#         discount = bill * 15/100
        
#     final_amount = bill - discount

#     print("Discount =", discount)
#     print("Final Amount =", final_amount)
    
    
 # ------------------------------------------------------------------------------------
#  2. Take three different numbers as input. 
# Print the largest number. If any two or all three numbers are equal, print an
# appropriate message instead of incorrectly declaring a unique largest number. (5 marks)       
 # ------------------------------------------------------------------------------------
 
# num1 = int(input("enter first number:"))
# num2 = int(input("enter second number:"))
# num3 = int(input("enter third number:"))

# if num1 == num2 or num2==num3 or num1==num2==num3:
#     print("yes")
# else:
#     print("no")

# ------------------------------------------------------------------------------------
# 3. Take a year as input and determine whether it is a leap year.
# A year is a leap year if it is divisible by 400, or if it is
# divisible by 4 but not by 100. Print “Leap Year” or “Not a Leap Year”. (5 marks)
# ------------------------------------------------------------------------------------

# year = int(input("Enter a year: "))

# if year % 400 == 0:
#     print("Leap year.")

# elif year % 100 == 0:
#     print("Not a leap year.")

# elif year % 4 == 0:
#     print("Leap year.")

# else:
#     print("Not a leap year.")

# ------------------------------------------------------------------------------------
# Section B — for Loops (2 × 5 = 10 marks)
# 4. Take a positive integer n as input. 
# Using a for loop, calculate and print the sum of all numbers from 1 to n that are
# divisible by either 3 or 5. 
# Count a number only once even if it is divisible by both. (5 marks)
# ------------------------------------------------------------------------------------

# num = int(input("enter a number:"))
# total =0
# for i in range (1,num+1):
#     if i % 3 ==0 or i % 5 == 0:
#         total += i
# print(total)

# ------------------------------------------------------------------------------------
# 5. Take a positive integer as input and print its multiplication table from 1 to 10. 
# However, skip the rows where the product is an even number. 
# Use a for loop and a conditional statement. (5 marks)
# ------------------------------------------------------------------------------------

# num = int(input("Enter a positive number: "))

# for i in range(1, 11):
#     product = num * i

#     if product % 2 != 0:
#         print(num, "x", i, "=", product)

# ------------------------------------------------------------------------------------
# Section C — Multiple Choice Questions (10 × 1 = 10 marks)
# ----------------------------------------------------------------------------------

# 6. What is printed by this code?
# x = 12
# if x % 3 == 0 and x % 4 == 0:
# print("A")
# elif x % 2 == 0:
# print("B")
# else:
# print("C")
# A) A B) B C) C D) A and B
# ------------------------------------------------------------------------------------
# x = 12
# if x % 3 == 0 and x % 4 == 0:
#     print("A")
# elif x % 2 == 0:
#     print("B")
# else:
#     print("C")

# answer = A
# ------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 7. What is the output?
# for i in range(2, 9, 2):
# print(i, end=" ")
# A) 2 4 6 8 B) 2 4 6 C) 2 3 4 5 6 7 8 D) 4 6 8
# ------------------------------------------------------------------------------------

# for i in range(2, 9, 2):
#     print(i, end=" ")
    
# answer = A

# ------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 8. Which condition correctly checks whether x is between 10 and 20, including both limits?

# A) x > 10 or x < 20 B) x >= 10 and x <= 20 C) x > 10 and x < 20 D) x == 10 and x == 20

# answer B
# ------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 9. How many times does the loop execute?
# for i in range(5, 0, -1):
# print(i)
# A) 4 B) 5 C) 6 D) Infinite

# ------------------------------------------------------------------------------------

# for i in range(5, 0, -1):
#     print(i)

# answer = B

# ------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------


# 10. What is printed?
# count = 0
# for i in range(1, 6):
# if i % 2 != 0:
# count += 1
# print(count)
# A) 2 B) 3 C) 4 D) 5
# ------------------------------------------------------------------------------------

# count = 0
# for i in range(1, 6):
#     if i % 2 != 0:
#         count += 1
#     print(count)
    
# Answer = B

# ------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 11. What is the value of list(range(3, 12, 3))?
# A) [3, 6, 9] B) [3, 6, 9, 12] C) [0, 3, 6, 9] D) [6, 9, 12]
# ----------------------------------------------------------------------------------

# Answer = B

# ----------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 12. If x = 15, which condition is true?
# A) x % 5 == 0 and x % 2 == 0 B) x % 3 == 0 and x % 5 == 0 C) x > 20 or x < 10 D) x == 10
# ----------------------------------------------------------------------------------

# answer =B

# ----------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 13. What is the output?
# for i in range(1, 4):
# for j in range(1, 3):
# print(i + j, end=" ")
# A) 2 3 3 4 4 5 B) 2 3 4 5 C) 1 2 3 1 2 3 D) 2 2 3 3 4 4
# ----------------------------------------------------------------------------------

# for i in range(1, 4):
#     for j in range(1, 3):
#         print(i + j, end=" ")
        
# Answer = A
# ----------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------

# 14. What does the else block do in an if–elif–else structure?
# A) Runs every time B) Runs only if the if condition is true C) Runs when none of the preceding conditions are true D)
# Repeats the code
# ----------------------------------------------------------------------------------

# Answer = C
# ----------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------
# 15. What is printed?
# total = 0
# for n in range(1, 5):
# total += n
# print(total)
# A) 4 B) 6 C) 10 D) 15
# ----------------------------------------------------------------------------------
# total = 0
# for n in range(1, 5):
#     total += n
# print(total)

# Answer = C