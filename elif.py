# =================================================================================
# =================================================================================

# 1. Any character is entered through the keyboard, write a 
# program to determine whether the character entered is a 
# capital letter, a small case letter, a digit or a special symbol. The  following  table  shows  the  range  of  ASCII  values  for  
# various characters. 
 
# Characters ASCII Values 
# A – Z - 65 – 90
# a – z - 97 – 122 
# 0 – 9 - 48 – 57 
# special symbols 0 - 47, 58 - 64, 91 - 96, 123 - 127 
# =================================================================================

# char = input("Enter any character: ")

# if char >= "A" and char <= "B":
#     print("Capital Letter")

# elif char >= "a" and char <= "b":
#     print("Small Letter")

# elif char >= "0" and char <= "9":
#     print("Digit")

# else:
#     print("Special Symbol")

# =================================================================================
# =================================================================================

# 2. A  certain  grade  of  steel  is  graded  according  to  the  following  
# conditions:  
# (i) Hardness must be greater than 50 
# (ii) Carbon content must be less than 0.7 
# (iii) Tensile strength must be greater than 5600  

# The grades are as follows: 
# Grade is 10 if all three conditions are met 
# Grade is 9 if conditions (i) and (ii) are met 
# Grade is 8 if conditions (ii) and (iii) are met 
# Grade is 7 if conditions (i) and (iii) are met 
# Grade is 6 if only one condition is met 
# Grade is 5 if none of the conditions are met  

# Write a program, which will require the user to give values of 
# hardness,  carbon  content  and  tensile  strength  of  the  steel  
# under consideration and output the grade of the steel.

# =================================================================================

# hardness = int(input("Enter hardness: "))
# carbon = float(input("Enter carbon content: "))
# tensile = int(input("Enter tensile strength: "))

# if hardness > 50 and carbon < 0.7 and tensile > 5600:
#     print("Grade 10")

# elif hardness > 50 and carbon < 0.7:
#     print("Grade 9")

# elif carbon < 0.7 and tensile > 5600:
#     print("Grade 8")

# elif hardness > 50 and tensile > 5600:
#     print("Grade 7")

# elif hardness > 50 or carbon < 0.7 or tensile > 5600:
#     print("Grade 6")

# else:
#     print("Grade 5")

# =================================================================================
# =================================================================================

# 3. A library charges a fine for every book returned late. For first 
# 5 days the fine is 50 paise, for 6-10 days fine is one rupee and 
# above 10 days fine is 5 rupees. If you return the book after 30 
# days  your  membership  will  be  cancelled.  Write  a  program  to  
# accept  the  number  of  days  the  member  is  late  to  return  the  
# book and display the fine or the appropriate message. 

# =================================================================================

# number_of_days = int(input("enter number of days :"))

# if number_of_days <= 5:
#     fine = number_of_days * 0.50
#     print("Fine =", fine, "rupees")

# elif number_of_days <= 10:
#     fine = number_of_days * 1
#     print("Fine =", fine, "rupees")

# elif number_of_days <= 30:
#     fine = number_of_days * 5
#     print("Fine =", fine, "rupees")

# else:
#     print("Your membership is cancelled")

# =================================================================================
# 4. If the three sides of a triangle are entered through the 
# keyboard,  write  a  program  to  check  whether  the  triangle  is  
# isosceles, equilateral, scalene .
# =================================================================================

# side1 = int(input("Enter first side: "))
# side2 = int(input("Enter second side: "))
# side3 = int(input("Enter third side: "))

# if side1 == side2 == side3:
#     print("Equilateral Triangle")

# elif side1 == side2 or side2 == side3 or side1 == side3:
#     print("Isosceles Triangle")

# else:
#     print("Scalene Triangle")

# =================================================================================
# 5. The policy followed by a company to process customer orders 
# is given by the following rules: 
# (a)  If  a  customer  order  is  less  than  or  equal  to  that  in  stock  
# and has credit is OK, supply has requirement. 
# (b)  If has credit is not OK do not supply. Send him 
# intimation. 
# (c)  If  has  credit  is  Ok  but  the  item  in  stock  is  less  than  has  
# order,  supply  what  is  in  stock.  Intimate  to  him  data  the  
# balance will be shipped.  
# Write a C program to implement the company policy.
# =================================================================================

# order = int(input("Enter customer order quantity: "))
# stock = int(input("Enter stock quantity: "))

# credit = input("Is customer credit OK? (yes/no): ")

# if credit == "no":
#     print("Do not supply the order.")
#     print("Send intimation to customer.")

# elif credit == "yes" and order <= stock:
#     print("Supply full order:", order)

# elif credit == "yes" and order > stock:
#     print("Supply available stock:", stock)
#     balance = order - stock
#     print("Balance quantity:", balance)
#     print("Balance will be shipped later.")

# else:
#     print("Invalid credit status.")

# =================================================================================
# 6. Create a program that asks the user to input their age and gender. If the 
# person is female and their age is between 18 and 25, display "You are eligible 
# for the women's scholarship." For males, display "You are not eligible for the 
# women's scholarship." For other age ranges, display "You are not eligible for 
# any scholarships."
# =================================================================================

# age = int(input("enter your age :"))
# gender = input("enter your gender :")

# if gender == "female" and age >=18 and age <= 25:
#     print ("You are eligible for the women's scholarship")
# elif gender is "male":
#     print("You are not eligible for the women's scholarship")
# else:
#     print("You are not eligible for any scholarships")

# =================================================================================
# 7. Write a C program to input marks of five subjects Physics, Chemistry, Biology, 
# Mathematics and Computer. Calculate percentage and grade according to 
# following: 
# Percentage >= 90% : Grade A 
# Percentage >= 80% : Grade B 
# Percentage >= 70% : Grade C 
# Percentage >= 60% : Grade D 
# Percentage >= 40% : Grade E 
# Percentage  < 40% : Grade F
# =================================================================================

# physics = int(input("Marks of physics :"))
# chemistry = int(input("Marks of chemistry :"))
# biology = int(input("Marks of biology :"))
# mathematics = int(input("Marks of mathematics :"))
# computer = int(input("Marks of computer :"))

# obtained_marks = (physics + chemistry + biology + mathematics + computer)
# total_marks = 500
# percentage = obtained_marks / total_marks  * 100

# print("Total marks =", obtained_marks)
# print("percentage =", percentage,"%")

# if  percentage >= 90:
#     print("Grade A") 
# elif percentage >= 80 :
#     print(" Grade B ") 
# elif percentage >= 70 : 
#     print("Grade C") 
# elif percentage >= 60 :
#     print(" Grade D") 
# elif percentage >= 40 :
#     print(" Grade E") 
# elif percentage  < 40 :
#     print(" Grade F ")

# =================================================================================
# 8. Write a C program to read temperature in centigrade and display a suitable 
# message according to the temperature state below: 
# Temp < 0 then Freezing weather 
# Temp 0-10 then Very Cold weather 
# Temp 10-20 then Cold weather 
# Temp 20-30 then Normal in Temp 
# Temp 30-40 then Its Hot 
# Temp >=40 then Its Very Hot 
# =================================================================================

# temperature = float(input("Enter temperature in Centigrade :"))
# print("Temperature =", temperature)

# if temperature <=0:
#     print("Freezing weather")
# elif temperature >0 and temperature <= 10:
#     print("Very Cold weather")
# elif temperature >=10 and temperature <= 20:
#     print("Cold weather")
# elif temperature >=20 and temperature <= 30:
#     print("Normal weather")
# elif temperature >=30 and temperature <= 40:
#     print("Hot weather")
# elif temperature >=40:
#     print("Very Hot weather")

# =================================================================================
# 9. Write a program that asks the user to enter a year. Determine whether the
# year is a leap year or not. If it is a leap year, display "Leap year." Otherwise, 
# display "Not a leap year." (Leap years are divisible by 4, but not divisible by 
# 100 unless they are also divisible by 400.)
# =================================================================================

# year = int(input("Enter a year: "))

# if year % 400 == 0:
#     print("Leap year.")

# elif year % 100 == 0:
#     print("Not a leap year.")

# elif year % 4 == 0:
#     print("Leap year.")

# else:
#     print("Not a leap year.")

# =================================================================================
# 10. Write a C program to input any alphabet and check whether it is vowel or 
# consonant. 
# =================================================================================

# Char = input("Enter any alphabet: ")

# if Char.lower() in "aeiou":
#     print("Vowel")
# else:
#     print("Consonant")

# =================================================================================
# 11. Voting Eligibility with Category
# Input age of a person:
# Below 18 → “Not Eligible”
# 18–24 → “Eligible: Young Voter”
# 25–59 → “Eligible: Adult Voter”
# 60+ → “Eligible: Senior Citizen Voter”
# =================================================================================

# age = int(input("enter your age :"))
# if age < 18:
#     print("not eligible")
# elif age >= 18 and age <=24 :
#     print("eligible : young voter")
# elif age >= 25 and age <=59 :
#     print("eligible : adult voter")
# elif age >= 60 :
#     print("eligible : senior citizen voter")

# =================================================================================
# 12. Number Sign & Even/Odd
# Input an integer. Print:
# “Positive Even”
# “Positive Odd”
# “Negative Even”
# “Negative Odd”
# “Zero”
# =================================================================================

# num = int(input("Enter a number: "))

# if num == 0:
#     print("Zero")

# elif num > 0 and num % 2 == 0:
#         print("Positive Even")
# elif num > 0 and num % 2 != 0:
#     print("Positive Odd")

# elif num <0 and num %2 == 0:
#     print("Negative Even")
# else:
#     print("Negative Odd")

# =================================================================================
# 13. Bus Fare Calculator
# Input age:
# Below 5 → Free
# 5–12 → Half ticket
# 13–59 → Full ticket
# 60+ → Senior citizen discount
# =================================================================================

# age = int(input("Enter your age: "))

# if age <= 5:
#     print("Free")

# elif age <= 12:
#     print("Half Ticket")

# elif age <= 59:
#     print("Full Ticket")

# elif age >= 60:
#     print("Senior Citizen Discount")

# =================================================================================
# 14. Number Range Labeler
# Input an integer and check which range it lies in:
# 1–10 → “Small”
# 11–100 → “Medium”
# 101–1000 → “Large”
# Above 1000 → “Extra Large”
# Below 1 → “Invalid”
# =================================================================================

# num = int(input("Enter a number: "))

# if num < 1:
#     print("Invalid")

# elif num <= 10:
#     print("Small")

# elif num <= 100:
#     print("Medium")

# elif num <= 1000:
#     print("Large")

# else:
#     print("Extra Large")

# =================================================================================
# 15. Time of Day
# Input time in 24-hour format (0–23). Print:
# 0–5 → “Midnight”
# 6–11 → “Morning”
# 12–17 → “Afternoon”
# 18–20 → “Evening”
# 21–23 → “Night”
# =================================================================================

# time = int (input("Enter the time in 24 hours: "))

# if 0 <= time <= 5:
#     print("midnight")
# elif 6 <= time <= 11:
#     print("morning")
# elif 12 <= time <= 17:
#     print("afternoon")
# elif 18 <= time <= 20:
#     print("evening")
# elif 21 <= time <= 23:
#     print("night")
# else:
#     print("invailed")
