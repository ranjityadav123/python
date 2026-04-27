a=[1,2,3,4,5,6]
print(type(a))
print(a[0])
# print(a[9]) index outof range
print(len(a))
print(a[-6])
#-6 to 5
#array
a=[1,2,3,4,5]
a=["1","hello","hi"]
a=[1,"ranjit",True,12.5]

name=["Ram", "Shyam", "Hari", "rakesh", "pc", "rc", "nc"]
print(name[1:5])
print(name[1:])
print(name[:6])
print(name[:])

name[1]="hari"
print(name)
'''
append
insert
extend
concate
'''
#append

name.append("krish")
name.append([1,2,3])
print(name)

#insert

name.insert(2,"insert")
name.insert(20,"it is wrong")
print(name)

#extend

a=[1,2]
b=[3,4]
a.extend(b)
print(a)
print(b)
b.extend(b)
print(b)
a.extend(b)
print(a)

# concate
print("......."*3)
a=[1,2]
b=[3,4]
c=a+b
print(c)
print(a,b)
print(b,a)

'''
del
remove
pop
clear

'''
data=['nasir','irfan','ramesh','suresh','dinesh','rakesh','mahesh']
del data[2]
print(data)


# pop
data.pop(2)
print(data)

deleted_name=data.pop()
print(data)
print(deleted_name)

#remove
data.reomve("irfan")
print(data)

#clear

data.clear()
print(data)

#sort

teachers=['nasir','irfan','ramesh','suresh','dinesh','rakesh','mahesh']
teachers.sort(reverse=True)
print(teachers)


data=['nasir','irfan','ramesh','suresh','dinesh','rakesh','mahesh']
print(data[10][1])
list_data=data[10]
print(list_data[1])

# to find the maximum and minimum value of the list
numbers=[12,34,45,56,67,78,90]
print(max(numbers))
print(min(numbers))
print(sum(numbers))

numbers.sort()
print(numbers[0],numbers[-1])


# membership operator

#in,not in
print(1 not in numbers)
