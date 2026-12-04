"""
/////////////////
POWER CALCULATOR
/////////////////
"""
print("Power Calculator")
input_a = int(input("Enter a base number: "))
input_b = int (input("Enter a power ("Exponent"): ")
print()

create = ("Variable is called result == 1: ") #I picked 1 and not zero becz adding zero changes nothing and multiplying zero destroys everything, but 1 doesn't change under multiplication

for i in range(1, exponent+1):
    result=result*base
    print("Step", i, ":result =", result)

print("\n answer:, base, "to the power", exponent, "=", result")