# =================================================================
# LEVEL 1 — BASIC NESTED IF
# =================================================================

# 1. Positive Number Checker
# • Take a number from the user.
# • First check whether the number is positive.
# • If positive, check whether it is greater than 100.
# • Display an appropriate message for each condition.

# ----------------------------------------------------------------

# num = int(input("Enter a num :"))

# if num > 0:
#     if num >100:
#         print("num is positive and greater than 100")
#     else:
#         print("num is smaller than 100")
# else:
#     print("num is negative")

# =================================================================

# 2. Age and Citizenship
# • Take age and citizenship status (yes/no) from the user.
# • First check whether the person is 18 or older.
# • Inside it, check whether the person is a citizen.
# • Display whether the person is eligible to vote.

# ----------------------------------------------------------------

# age = int(input("Enter age :"))
# citizenship = input("Enter citizenship (YES / NO):").strip().lower()  
#                                                                         (.strip().lower() use for inputs like 
#                                                                          Yes, YES or yes are all accepted.)

# if age >=18:
#     if citizenship == ("yes"):
#         print ("person is eligible for vote ")
#     else:
#         print("person is not have citizenship")
# else:
#     print("person is less than 18 year ")
#     print("Not eligible for vote")
    
# =================================================================

# 3. Number Comparison
# • Take two numbers.
# • First check whether the first number is greater than the second.
# • Inside it, check whether the first number is greater than 100.
# • Display the appropriate result.

# ----------------------------------------------------------------

# num1 = int(input("enter num1 :"))
# num2 = int(input("enter num2 :"))

# if num1 > num2:
#     if num1 > 100:
#         print("both condition is correct ")
#     else:
#         print("num1 is less thsn 100 ")
# else:
#     print("num1 is smaller than num2")

# =================================================================

# 4. Student Pass/Fail
# • Take marks of a student.
# • First check whether marks are greater than or equal to 40.
# • Inside it, check whether marks are greater than or equal to 75.
# • Display whether the student passed with distinction or simply passed.
# • If marks are below 40, display failed.

# ----------------------------------------------------------------

# marks = int (input ("Enter marks of student:"))

# if marks >=40:
#     if marks >=75:
#         print("student pass with distinction")
#     else:
#         print("student simply passed")
# else:
#     print("student fail")

# =================================================================

# 5. Driving License Eligibility
# • Take age and learner-license status.
# • First check whether age is 18 or above.
# • Inside it, check whether the person has a learner license (yes/no).
# • Display whether the person can apply for a driving license.

# ----------------------------------------------------------------

# age = int(input("Enter age:"))
# learner_license_status = input("Enter learner-license status YES / NO:").strip().lower()

# if age >= 18:
#     if learner_license_status == ("yes"):
#         print("The person can apply for a driving license")
#     else:
#         print("lerner license status is NO")
# else:
#     print("The person is under age")

# =================================================================
# LEVEL 2 — MODERATE
# =================================================================

# 6. Electricity Bill Category
# • Take electricity units consumed.
# • If units are greater than 100, check whether they are greater than 300.
# • Display the appropriate consumption category.
# • If units are 100 or less, display low consumption.

# ----------------------------------------------------------------

# units = int(input("Enter electricity units consumed:"))
# if units > 100:
#    if units >300:
#        print("high consumption")
#    else:
#        print("normal consumption")
# else:
#     print("low consumption")

# =================================================================

# 7. Employee Bonus
# • Take employee salary and years of experience.
# • First check whether salary is greater than ■50,000.
# • Inside it, check whether experience is greater than 5 years.
# • Display whether the employee receives a high bonus, normal bonus, or no bonus.

# ----------------------------------------------------------------

# salary = int(input ("Enter salary :"))
# experience = int (input("Enter year of experience :"))

# if salary >50000:
#     if experience > 5:
#         print("high bonus")
#     else:
#         print("normal bonus")
# else:
#     print("no bonus")

# =================================================================

# 8. Shopping Discount
# • Take shopping amount and membership status.
# • First check whether the amount is ■5,000 or more.
# • Inside it, check whether the customer is a member.
# • Members receive a higher discount than non-members.
# • Display the discount category.

# ----------------------------------------------------------------

# amount = int(input("Enter shopping amount:"))
# membership = input("Enter membership status YES/NO:").strip().lower()

# if amount >=5000:
    
#     if membership ==("yes"):
#         print("Members receive a higher discount")
    
#     else:
#         print("Members does not have membership")

# else:
#     print("amount is less than 5000")

# =================================================================

# 9. Exam Eligibility
# • Take attendance percentage and medical certificate status.
# • First check whether attendance is at least 75%.
# • If attendance is below 75%, check whether the student has a medical certificate.
# • Display whether the student is eligible for the exam.

# ----------------------------------------------------------------

# attendance = int(input("Enter your attendance percentage: "))
# medical = input("Do you have a medical certificate? (yes/no): ").strip().lower()

# if attendance >= 75:
#     print("You are eligible for the exam.")
# else:
#     if medical == "yes":
#         print("You are eligible for the exam on medical grounds.")
#     else:
#         print("You are not eligible for the exam.")

# =================================================================

# 10. Bank Loan Eligibility
# • Take salary and credit score.
# • First check whether salary is at least ■30,000.
# • Inside it, check whether the credit score is at least 700.
# • Display whether the person is eligible for the loan.

# ----------------------------------------------------------------

# salary = int (input("enter salary :"))
# credit_score = int(input("enter credit score :"))

# if salary >=30000:
#     if credit_score >=700:
#         print("eligible for loan")
#     else:
#         print("your credit score is low")
# else:
#     print("your salary is less than 30000")

# =================================================================
# LEVEL 3 — CHALLENGING
# =================================================================

# 11. Three-Number Analysis
# • Take three numbers.
# • First compare the first two numbers.
# • Inside the appropriate condition, compare the larger number with the third number.
# • Display the largest number.

# ----------------------------------------------------------------

# num1 = int(input("enter num1 :"))
# num2 = int(input("enter num2 :"))
# num3 = int(input("enter num3 :"))

# if num1 > num2:
#     if num1>num3:
#         largest = num1
#     else:
#         largest = num3
# else:
#     if num2 > num3:
#         largest = num2
#     else:
#         largest= num3
        
# print("largest number =" , largest)

# =================================================================
# 12. Student Grade System
# • Take marks and attendance percentage.
# • First check whether attendance is at least 75%.
# • Inside it, check the marks:
# • 90 or above → Grade A; 75–89 → Grade B; 60–74 → Grade C; below 60 → Grade D.
# • If attendance is below 75%, display Not Eligible.
# =================================================================

# marks = int (input("enter marks :"))
# attendence_percentage = int (input("enter attendence percentage :"))

# if attendence_percentage >=75:
    
#     if marks >=90:
#         print("Grade A")
        
#     elif marks <=89 and marks >=75:
#         print ("Grade B")

#     elif marks <=74 and marks >=60:
#         print ("Grade C")

#     elif marks >60:
#         print ("Grade D")

# else:
#     print("Not Eligible")

# =================================================================
# 13. ATM Withdrawal
# • Take account balance and withdrawal amount.
# • First check whether the withdrawal amount is positive.
# • Inside it, check whether the withdrawal amount is less than or equal to the balance.
# • Inside that, check whether the withdrawal amount is a multiple of 500.
# • Display the appropriate message.
# =================================================================

# account_balance = int(input ("enter account balance:"))
# withdrawal_amount = int (input("enter withdrawal amount:"))

# if withdrawal_amount > 0:
#     if withdrawal_amount <= account_balance:
#         if withdrawal_amount % 500 ==0:
#             print("Withdrawal successfull")
#         else:
#             print("Withdrawal ammount is not enough")
#     else:
#         print("insufficent balance")
# else:
#     print("Withdrawal ammount is lessthan 0")
    
# =================================================================
# 14. Login System
# • Take username and password.
# • First check whether the username is correct.
# • Inside it, check whether the password is correct.
# • If both are correct, check whether the account is active (yes/no).
# • Display the appropriate login message.
# =================================================================

# username = input("Enter username: ")
# password = input("Enter password: ")
# account = input("Is your account active? (yes/no): ")

# if username == "lakshya_.1k__":
#     if password == "Lakshya@#9370":
#        if account == "yes":
#             print("Login successful!")
#        else:
#            print("Your account is inactive.")            
#     else:
#         print("Incorrect password.")
# else:
#     print("Incorrect username.")
# =================================================================
# OR
# =================================================================
        
# username = input("Enter username: ")

# if username == "lakshya_.1k__":
#     password = input("Enter password: ")

#     if password == "Lakshya@#9370":
#         account = input("Is your account active? (yes/no): ")

#         if account == "yes":
#             print("Login successful!")

#         else:
#             print("Your account is inactive.")

#     else:
#         print("Incorrect password.")

# else:
#     print("Incorrect username.")

# =================================================================
# 15. Electricity Bill Calculation
# • Take units consumed.
# • First check whether units are greater than 0.
# • Inside it, check whether units are up to 100, 101–200, or above 200.
# • Calculate and display the bill according to the applicable rate.
# =================================================================



# =================================================================
# 17. Online Shopping Payment
# • Take order amount, wallet balance, and membership status.
# • First check whether the order amount is greater than 0.
# • Inside it, check whether the wallet has enough balance.
# • If sufficient, check membership status and calculate the applicable discount.
# • Display the final payment amount.
# =================================================================

# amount = int (input("enter amount:"))
# wallet_balance = int (input("enter walllet balance:"))
# membership_status = int(input("enter membership status:"))

# if amount > 0:
#     if wallet_balance > amount:
#         if membership_status == ("yes"):
#             discount =


