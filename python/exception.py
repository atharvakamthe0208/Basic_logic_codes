# print("--------------")
# try:
#     print(10/0)
# except ZeroDivisionError as e:
#     print(e)

# print("---------------")

# try:
#     ip=int(input("Enter yr age:"))
#     print(ip/0)
# except Exception as e:
#     print(e)

#multiple except block 
# try:
#     ip=int(input("Enter yr age:"))
#     print(ip/0)
# except ValueError as e:
#     print("Enter Only numbers :")
# except ZeroDivisionError:
#     print("dont divide by zero ")

#else = executes when there is no excption 
#finnally= executes each time whether there is exeption or not 

# try:
#     print(10/0)
# except:
#     print("something went wrong !")
# else:
#     print("when no exception occurs then only else block will execute ")
# finally:
#     print("is always executes if their is execution or not !")


#custom raise 
class pwdnotmatch(Exception):
    pass

try:
    if 1234==int(input("Enter yr pwd to check ")):
        print("pwd match")
    else:
        raise pwdnotmatch("pwd not matched ")
except pwdnotmatch as e:
    print(e)
    