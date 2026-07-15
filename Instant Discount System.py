print("=" * 50)
print("\tInstant Discount System")
print("=" * 50)

print("\t\tWELCOME!\n")

try:
    value = float(input("Please! Enter the value "))
except ValueError:
    print("This's not a valid input")
    exit()

if value < 100:
    print(f"\nThe value you have entered: {value}")
    print(f"There's no Discount\nvalue after Discount: {value}")
elif value >= 100 and value < 500:
    print(f"\nThe value you have entered: {value}")
    print(f"The Discount is 10%\nvalue after Discount: {value - (value * 0.1)}")
else:
    print(f"\nThe value you have entered: {value}")
    print(f"The Discount is 20%\nvalue after Discount: {value - (value * 0.2)}")

##################################################################################################################################

# print("=========================================")
# print("\tInstant Discount System")
# print("=========================================")

# print("\t\tWELCOME!\n")

# try:
#     value = float(input("Please! Enter the value "))


#     if value < 100:
#         print(f"\nThe value you have entered: {value}")
#         print(f"There's no Discount\nvalue after Discount: {value}")
#     elif value >= 100 and value < 500:
#         print(f"\nThe value you have entered: {value}")
#         print(f"The Discount is 10%\nvalue after Discount: {value - (value * 0.1)}")
#     else:
#         print(f"\nThe value you have entered: {value}")
#         print(f"The Discount is 20%\nvalue after Discount: {value - (value * 0.2)}")

# except ValueError:
#     print("This's not a valid input")

