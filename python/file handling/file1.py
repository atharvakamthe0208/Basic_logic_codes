try:
    f=open("demo.txt",'x')#X mode -to create the file
    print(f,"File Created !")
except:
    print("File already exist !")

f=open("demo.txt",'w')#w mode - to write in the file 
f.write("Hello file !")
print("Data Added ")

f=open("demo.txt",'a')#a mode -to append the data into the file 
f.write("\nLet's go ")
print("Data Added ")

#r=read()-all data
#readline()-single line
#readlines()-all data

f=open("Demo.txt",'r')#r mode -to read te data from the file 
print(f.read())

with open('demo.txt','r')as f:
    print(f.readlines())


#print(f.read())-this will throw an error as after the indentetion is closed the file gets automatically closed 