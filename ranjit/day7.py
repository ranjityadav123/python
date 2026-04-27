a=[1,2,3,4,5]
a[0]=100
print(a)

a=(1,2,"hello",3,4,5)
print(type(a))
print(len(a))
# a[0]=100
# print(a)

a={1,2,3,"test","nepal",1,1,2,2,"test"}
print(type(a))

b=list(a)
b.append("broadway")
print(b)
a=set(b)
print(a)


  #function

print("function............")

def test():
    print("this is true")
    print("you are ready to call")

test()

def check_even_num():
    n=10
    if n%2==0:
        return"even"
    else:
        return"odd"
print(check_even_num())  