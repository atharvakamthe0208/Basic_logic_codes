from gpay import gpay
from phonepay import phonepay
from cash import cash

def payment (obj):
    obj.pay()


ch=int(input("1.gpay\n2.phonepay\n3.cash\n Enter your choice :"))

if ch==1:
    payment(gpay())
elif ch==2:
    payment(phonepay())
elif ch==3:
    payment(cash())