def add(a,b):
    return a+b
def mul(c,d):
    return c*d
def min(e,f):
    return e-f
def div(g,h):
    return g/h
print(" 1.Addition \n 2.Multiplication \n 3.Minus \n 4.Division")
choice = int(input("ENTER A NUMBER OR ELSE YOUR IN... wh... what was my script again. Oh yeah right. ENTER A NUMBER OR ELSE YOUR IN PRISON!"))
if choice == 1:
    num1 = int(input("FIRST NUMBER NOW : "))
    num2 = int(input("NOW SECOND NUMBER : "))
    sum = add(num1,num2)
elif choice == 2:
    num1 = int(input("FIRST NUMBER NOW : "))
    num2 = int(input("NOW SECOND NUMBER : "))
    sum = mul(num1,num2)
elif choice == 3:
    num1 = int(input("FIRST NUMBER NOW : "))
    num2 = int(input("NOW SECOND NUMBER : "))
    sum = min(num1,num2)
elif choice == 4:
    num1 = int(input("FIRST NUMBER NOW : "))
    num2 = int(input("NOW SECOND NUMBER : "))
    sum = div(num1,num2)
else:
    print("INVALID CHOICE")
print(sum)
