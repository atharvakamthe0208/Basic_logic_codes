#iterator

x=[10,20,30]
x=iter(x)
print(x)#iterator objct 
print(next(x))
print(next(x))
print(next(x))
#print(next(x))# throws an error as there is no element prenet in the list error = stopiteration 

#generator 
def xyz():
    yield 10
    yield 20


x=xyz()
print(next(x))
op=next(x)
print(op**2)
#print(next(x))


def data():
    yield "rahul"
    yield "ram"
    yield "gita"

x=iter(data())
print("hello ",next(x))
print("How are you ",next(x))
print("What are you doing ?",next(x))