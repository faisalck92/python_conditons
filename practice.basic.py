# # # # # # # print(54+6) 
# # # # # # age = 18 # initializing the age 
# # # # # # if age >= 18 : # if statement checking if the given ststement greater than equal
# # # # # #     print ('Eligible to vote ') # codition true
# # # # # age = int(input("enter your age:"))
# # # # # if age <18 :
# # # # #     print ('you are not eligible to vote')
# # # # # if age >=18:
# # # # #     print ("you are eligible to vote")
# # # # # if age >= 21:
# # # # #     print ('you are a smart guy')
# # # # # if age>=70:
# # # # #     print ('you are a senior senitizen')
# # # # age = int(input("Enter your age: "))
# # # # if age >= 18:
# # # #     print ('you are eligibl o vote')
# # # # else:
# # # #     print ('you are not eligible to vote')    
# # # #********* NESTED IF ELSE********* #
# # # password = input("ENTER YOUR PASSWORD: ")
# # # if len(password)>= 8:
# # #     if any(char.isdigit() for char in password):
# # #         print("password is strong.")
# # #     else:
# # #         print("passwrod must contain atleast one number")
# # # else:
# # #     print("password is too short . it must be 8 character long")    
# # marks = int(input("Enter your marks: "))  
  
# # # nested if-else statement: checking if the user passed with distinction or not  
# # if marks >= 40: # checking if the user got marks greater than or equal to 40  
# #   # outer if block  
# #   if marks >= 75: # checking if the user got marks greater than or equal to 75  
# #     # inner if block  
# #     print("Congratulations! You passed with distinction.")  
# #   else:  
# #     # inner else block  
# #     print("You passed the exam.")  
# # else:  
# #   # outer else  
# #   print("You failed the exam. Better luck next time.")  
#      *********IF ELIF ELSE*************
# temperature = int(input("ENTER THE TEMPERTAURE IN CELSIUS:"))
# if temperature >= 30:
#     print ("it's a hot day.")
# elif temperature >=20:
#     print("the weather is warm.")
# elif temperature >= 10:
#     print("it's a cool day")
# else:
#     print("it's a cold day")            
marks = int(input("Enter your marks: "))  
  
# if-elif-else statement: grading marks  
if marks >= 85: # if marks is greater or equal to 90, printing A  
  print("Grade: A")  
elif marks >= 65: # if marks is greater or equal to 80, printing B  
  print("Grade: B")  
elif marks >= 50: # if marks is greater or equal to 70, printing C  
  print("Grade: C")  
elif marks >= 33: # if marks is greater or equal to 60, printing D  
  print("Grade: D")  
else: # if marks is less than 90, printing F  
  print("Grade: F")