'''maths = int(input("Enter the maths marks: "))
bio = int(input("Enter the biology marks: "))
chem = int(input("Enter the chemistry marks: "))
phy = int(input("Enter the physics marks: "))
eng = int(input("Enter the english marks: "))

total = maths + bio + chem + phy + eng
average = total / 5

print("Total marks:", total)
print("Average marks:", average)'''

#customer bills
'''itemname = input("Enter the item name: ")
quantity = int(input("Enter the number of items needed: "))
ppi = float(input("Enter the price per item: "))

total_cost = quantity * ppi
gst = total_cost * 0.18
final_amount = total_cost + gst

print("Item name:", itemname)
print("Total cost of the items is:", total_cost)
print("GST 18% included:", gst)
print("Final amount:", final_amount)'''

# calculator
'''int1 = int(input("Enter first number: "))
int2 = int(input("Enter second number: "))

add = int1 + int2
sub = int1 - int2
multi = int1 * int2
div = int1 / int2

print("Addition of", int1, "and", int2, "is:", add)
print("Subtraction of", int1, "and", int2, "is:", sub)
print("Multiplication of", int1, "and", int2, "is:", multi)
print("Division of", int1, "and", int2, "is:", div)'''

#daily expense calculator
'''date = str(input("Enter the date: "))
food = float(input("Enter the Food expenses of : Rs."))
travel = float(input("Enter the Travel expenses of : Rs."))
mis = float(input("Enter the miscillenous expenses of : Rs."))

total = food+travel+mis
average = total/3

print("Total expense of",date,"is Rs.",total)
print("Average expense of", date, "is Rs.",average)'''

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

# to calculate simple interest

'''p = float(input("Enter the principal amount: "))
t = float(input("Enter the time (in years): "))
r = float(input("Enter the rate of interest: "))

si = (p * t * r) / 100

print("Simple Interest is:", si)'''

#ATM dispatch
#only rs.5000 and rs.200 notes are available
# take an amount as input from user
# if amount was dischargeable , print ("discharge cash")
# else print ("denomination of the cash")
amount = int(input("Enter the amount: "))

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
        print("Denomination of the cash")


'''amount = int(input("Enter the amount: "))

for i in range(amount // 500 + 1):
    if (amount - i * 500) >= 0 and (amount - i * 500) % 200 == 0:
        print("discharge cash")
        break
else:
    print("denomination of the cash")'''

