# Write a Python program that:
# - Takes two numbers as input.
# - Divides the first number by the second.
# - Handles ZeroDivisionError.
# - Handles ValueError if the user enters something other than a valid number.
num1 = input("enter the 1st number:")
num2 = input("enter the 2nd number:")
try:
    division = int(num1)/int(num2)
    print(division)
except ZeroDivisionError:
    print("cant divide by 0")
except ValueError:
    print("wrong value entered")
finally:
    print("program execution completed")
# Write a program that:
# 1. Opens data.txt in read mode.
# 2. Reads and prints its contents.
# 3. Handles FileNotFoundError.
# 4. Uses else to print "File read successfully".
# 5. Uses finally to print "Program execution completed". 
try:
    with open("data.txt","r") as f:
        out = f.read()
        print(out)
except FileNotFoundError as e:
    print(e)
else:
    print("file read successfully")
finally:
    print("program execution completed")
# Create a custom exception named InvalidAgeError.

# Requirements:
# 1. Create InvalidAgeError by inheriting from Python's built-in Exception class.
# 2. Take age as input.
# 3. If age is below 18, raise InvalidAgeError.
# 4. Otherwise, print "Eligible for registration".
# 5. Handle InvalidAgeError using try-except.
# 6. Also handle ValueError if the user enters something other than an integer.     

class InvalidAgeError(Exception):
    pass


try:
    age = int(input("Enter your age: "))

    if age < 18: #agr aaisa hua to python code aage badhega hi nhi and is error ke corresponding except block search karne lagega 
        raise InvalidAgeError("Age must be at least 18 years")

    print("Eligible for registration")

except ValueError:
    print("Please enter a valid integer")

except InvalidAgeError as e:
    print(e)





                    


            