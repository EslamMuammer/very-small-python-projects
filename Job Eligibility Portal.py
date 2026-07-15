print("*" * 50)
print("\tJob Eligibility Portal")
print("*" * 50)

print("\t\tWELCOME!")
print("Please! Answer the following question to proceed with your application")


y_n = input("Q1: (y,n)\nAre you proficient in Python (at least entry level)? (y/n): " ).lower()

if y_n not in("y", "n"):
    print(f"You entered '{y_n}'. Please enter only y or n.")
    exit()
else:
    print(f"you have entered {y_n}")

try:
    exper = int(input("Q2: (enter a number)\nHow many years of experience do you have or how many projects have you done?: "))
except ValueError:
    print("That's not a number")
    exit()
print(f"you have entered {exper}")

cer = input("Q3: (y,n)\nDo you have any university degree or intensive bootcamps certificates? (y/n): ")

if cer not in("y", "n"):
    print(f"You entered '{cer}'. Please enter only y or n.")
    exit()
else:
    print(f"you have entered {cer}")


if y_n == "y" and (exper >= 2 or cer == "y"):
    print("Congratulations! You have been accepted to the next stage of the interview process.")
else:
    print("Sorry, your current qualifications do not match the job requirements.")