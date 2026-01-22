#ATM dispatch
#only rs.5000 and rs.200 notes are available
# take an amount as input from user
# if amount was dischargeable , print ("discharge cash")
# else print ("denomination of the cash")
#method 1
'''amount = int(input("Enter the amount: "))

if amount % 100 != 0 or amount < 200:
    print("Denomination of the cash")
else:
    for five_hundreds in range(amount // 500, -1, -1):
        remaining = amount - (five_hundreds * 500)
        if remaining % 200 == 0:
            two_hundreds = remaining // 200
            print("Discharge cash")
            print("₹500 notes:", five_hundreds)
            print("₹200 notes:", two_hundreds)
            break
    else:
        print("Denomination of the cash")'''

#method 2
'''amount = int(input("Enter the amount: "))

for i in range(amount // 500 + 1):
    if (amount - i * 500) >= 0 and (amount - i * 500) % 200 == 0:
        print("discharge cash")
        break
else:
    print("denomination of the cash")'''

# find the largest
'''int1 = int(input("Enter the first number: "))
int2 = int(input("Enter the second number: "))
int3 = int(input("Enter the third number: "))

if int1 > int2:
    if int1 > int3:
        print(int1)
    else:
        print(int3)
else:
    if int2 > int3:
        print(int2)
    else:
        print(int3)'''