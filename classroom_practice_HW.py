# =====================================================================
# 1. Electricity Bill Calculator
# Input the number of electricity units consumed.
# If units ≤ 100, charge ■5 per unit. Otherwise, 
# charge ■5 for the first 100 units and ■8 for the remaining units.
# Calculate and display the total bill.
# --------------------------------------------------------------------
# units = int(input("Enter electricity units: "))

# if units <= 100:
#     bill = units * 5

# else:
#     bill = (100 * 5) + ((units - 100) * 8)

# print("Total electricity bill =", bill)
    

# =====================================================================
# 2. Salary Bonus Calculator
# Input an employee's basic salary and years of service.
# If years of service ≥ 5, calculate a 12% bonus. Otherwise, calculate a 5% bonus.
# Display the bonus and final salary.

# Formula(s):
# • Bonus = Basic Salary × Bonus Rate / 100
# • Final Salary = Basic Salary + Bonus
# --------------------------------------------------------------------

# salary = float(input("Enter basic salary: "))
# years = int(input("Enter years of service: "))

# if years >= 5:
#     bonus = salary * 12 / 100

# else:
#     bonus = salary * 5 / 100

# final_salary = salary + bonus

# print("Bonus =", bonus)
# print("Final salary =", final_salary)
    
# =====================================================================
# 3. Shopping Discount
# Input the total shopping amount.
# If the amount is greater than ■10,000, give a 20% discount. Otherwise, give a 10% discount.
# Calculate the discount, GST of 5% on the discounted amount, and final payable amount.
# Formula(s):
# • Discount = Shopping Amount × Discount Rate / 100
# • Discounted Amount = Shopping Amount − Discount
# • GST = Discounted Amount × 5 / 100
# • Final Amount = Discounted Amount + GST
# --------------------------------------------------------------------

# amount = int(input("Enter total shopping amount:"))
# if amount >10000:
#     discount = amount * 20/100
# else:
#     discount = amount *10/100

# discount_amount = amount-discount
# GST = discount_amount * 5/100
# Final_amount = discount_amount+GST

# print ("Discount =",discount)
# print ("Discount amount =",discount_amount)
# print("GST =", GST)
# print ("Final amount =", Final_amount)

# =====================================================================
# 4. Loan Eligibility
# Input salary and existing monthly EMI.
# Calculate the EMI ratio. If the ratio is ≤ 40%, display Loan Eligible; otherwise display Loan Not Eligible.
# Formula(s):
# • EMI Ratio = (Existing EMI / Salary) × 100
# --------------------------------------------------------------------

# salary= int(input("Enter salary :"))
# existing_emi = int(input("Enter existing monthly EMI :"))

# emi_ratio= (existing_emi /salary) *100

# if emi_ratio <= 40:
#     print("Loan Eligible")
# else:
#     print("Loan not Eligible")

# =====================================================================
# 5. Triangle Area Validation
# Input the three sides of a triangle. First check whether the sides can form a triangle using a + b > c (where c is
# the largest side). If valid, calculate the semi-perimeter and area using Heron's formula. Otherwise, display
# Invalid Triangle.
# Formula(s):
# • s = (a + b + c) / 2
# • Area = √(s × (s − a) × (s − b) × (s − c))
# • Triangle is valid when a + b > c, with c as the largest side
# --------------------------------------------------------------------
# side1 =int(input("enter first side of triangle:"))
# side2 =int(input("enter second side of triangle:"))
# side3 =int(input("enter third side of triangle:"))

# vaild_triangle = side1 + side2 > side3 
# if vaild_triangle:
#     semi_perimeter = ( side1 + side2 + side3 )/2
#     area = (semi_perimeter *(semi_perimeter -side1)*(semi_perimeter -side2)*(semi_perimeter -side3))
#     print("Semi perimeter =", semi_perimeter)
#     print("Area =", area)
# else:
#     print("Invaild Triangle")

# =====================================================================

