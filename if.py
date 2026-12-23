# =============================================================
# 1. salary and bonus 
# =============================================================

# salary = int(input("Enter employee salary: "))
# work_year = int(input("Enter working years of employee: "))

# if work_year >= 5:
#     bonus= salary * 12 /100 
# else:
#     bonus = salary * 5 /100
# final_salary = bonus + salary

# print ("bonus=", bonus)
# print ("salary=", final_salary)

# ==============================================================
# Shopping Discount
# ==============================================================


# amount= int(input("enter the amount :"))
# if amount > 10000:
#     discount = amount * 20 / 100
# else:
#     discount = amount * 10 /100
    
# discount_amount = amount - discount

# GST = discount_amount* 5/100

# final_amount=discount_amount + GST

# print("amount =", amount)
# print("discount =", discount)
# print ("GST =", GST)
# print ("final_amount = ", final_amount)


# ========================================================
# Loan Eligibility
# ========================================================

# salary=int(input("enter salary:"))
# existing_EMI = int(input("enter existing_EMI:"))

# EMI_ratio = (existing_EMI/salary)*100

# print("EMI_ratio =", EMI_ratio)

# if EMI_ratio <= 40:
#     print ("Eligible")
# else:
#     print("Not Eligible")


# ========================================================
# Triangle Area Validation
# ========================================================

# side1 = int(input("Enter first side: "))
# side2 = int(input("Enter second side: "))
# side3 = int(input("Enter third side (largest): "))

# if side1 + side2 > side3:

#     semi = (side1 + side2 + side3) / 2

#     area = (semi * (semi - side1) * (semi - side2) * (semi - side3))

#     print("Semi_perimeter =", semi)
#     print("Area =", area)

# else:
#     print("Invalid Triangle")

# ========================================================
# Profit or Loss Calculator
# ========================================================

# cost_price= int(input("enter cost price:"))
# selling_price = int(input("enter selling price:"))

# profit = selling_price - cost_price
# loss = cost_price - selling_price
# profit_percentage = (profit / cost_price) * 100
# loss_percentage = (loss / selling_price) * 100

# if selling_price > cost_price:
#     print("profit =", profit)
#     print("profit % =" , profit_percentage)
# else:
#     print("loss =", loss)
#     print("loss% =" , loss_percentage)
    

# ======================================================
# Employee Overtime Salary
# ========================================================

# basic_salary = int(input("enter salary:"))
# overtime_hours = int(input("enter overtime hours:"))

# if overtime_hours > 20:
#     overtime_rate = 300

# else:
#      overtime_rate = 200
    
# overtime_pay = overtime_hours * overtime_rate
# total_salary = basic_salary + overtime_pay

# print ("Basic salary =", basic_salary)
# print("Over time rate =" , overtime_rate)
# print("Over Pay =", overtime_pay)
# print ("Total salary =", total_salary)

# ========================================================
# BMI Calculator
# ========================================================

# weight = int(input(" enter your weight in KG :"))
# height= int (input("enter your height in meters :"))

# BMI = weight / (height * height)
# print ("BMI = ", BMI)

# if BMI< 18.5:
#     print ("Under Weight")
# else:
#     print("Normal")

# ========================================================
# Mobile Data Usage Bill
# ========================================================

# data_usage = int (input("Mounthly data usage in GB:"))

# if data_usage <= 10:
#     charge = data_usage * 30
# else:
#     charge = (10 * 30) + ((data_usage -10) *50)
    
# print ("data_usage = ", data_usage)
# print ("charge =" , charge)

