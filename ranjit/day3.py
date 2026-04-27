# if condition
if(2==2):
    print("this is true condition")
    print("this is true inside condition")
else:
    print("this condition is not true")

num=1112312
if(num%2==0):
    print(f"{num} is even")
else:
    print(f"{num} is odd") 
     
marks=75
if marks<0 or marks>100:
    print("wrong input")
elif marks>=90:
    print("a")
elif marks>=80:
    print("b")
elif marks>=70:
    print("c")
else:
    print("fail")

age=20
country="nepal"
if age>18:
    if country=="Nepal".lower():
        print("Eligible for license")
    else:
        print("Not eligible for license")
else:
    print("Minor")

is_raining=True
if not(is_raining):
    print("you can go outside")

gender="M"
if gender=="M":
    print("Male")
else:
    print("Female")

data="Male" if gender=="M" else"Female"
print(data)

a=[1,2,3,4,5]
a=[]
a=[1,2,"hello","1",True,None]
print(type(a))
print(a[2])
print(len(a))
#print(a[7])
#check if a number is positive and if yes ,check it is even or odd
# movie ticket pricing
# age based pricing(child/adult/senior)
# Weekend discount


# comparison operator
#     