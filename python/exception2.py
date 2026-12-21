print("=============BANK SYSTEM==================")

class insuuficient(Exception):
    pass

try:
    a=int(input("Enter amount to be withdraw :"))
    if a>0 and a<10000:
        print(a,"amount withdrawn ")
    else :
        raise insuuficient("Insufficient fund in the Account  ")
except insuuficient as e:
    print(e)