user_input=int(input("Enter a number 1 to 50: "))

tries=5

while "tries"==5:
    if user_input<=10:
        print("Is your number 6?")
        for i in range(1,5):
        print("4 tries left")
    elif user_input<=20:
         print("Is your number 16?")
    for i in range(1,5):
            print("3 tries left")
    elif user_input<=30:
        print("Is your number 26?")
    for i in range(1,5):
             print("2 tries left")
    elif user_input<=40:
        print("Is your number 36?")
    for i in range(1,5):
            print("1 tries left")
    elif user_input<=50:
        print("Is your number 46?")
    for i in range(1,5):
            print("0 tries left")
    else:
        print("Tries ran out")


print("Tries Ran out!!!")
print("Did i guess your number?")