total_customer = 0

total = 0

currency_t_100 = 0; currency_t_50 = 0; currency_t_10 = 0; currency_t_1 = 0

remaining = 0

# logic begins

while True:
    name = str(input("Enter your name: "))
    amount = (input("Enter the amount to be withdrawn: "))
    total = total + amount
    # total += amount
    remaining = amount
    total_customer = total_customer + 1
    #total+=1

    c_100 = 0; c_5 = 0; c_10 = 0; c_1 = 0

    temp = 1

    print(f"\n Dispensing amount: {amount} to the customer: {name}\n")

    while remaining > 0:
        # If will here calculate for 100 bucks
        if temp == 1:
            c_100 = remaining//100
            if c_100 > 0:
                print(f"100 bucks x {c_100} notes are given")
            remaining = remaining % 100
            temp += 1
        #

        elif temp == 2:
            c_5 = remaining // 50
            if c_5 > 0:
                print(f"50 bucks x {c_5} notes are given")
            remaining = remaining % 50
            temp += 1

        #

        elif temp == 2:
            c_5 = remaining // 50
            if c_5 > 0:
                        print(f"50 bucks x {c_5} notes are given")
                    remaining = remaining % 50
                    temp += 1