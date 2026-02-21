#1st method
a=10
b=20
a,b=b,a
print(a,b)
#2nd method
a=10
b=20
temp=a
a=b
b=temp
print(a,b)
#3rd method
a=10
b=20
a=a+b
b=a-b
a=a-b
print(a,b)
#4th method
a=10
b=20
a=a+b
b=a-b
a=a-b
print("after swapping a=%d, b=%d" %(a,b))

a=2.6
b=3.9
a=a+b
b=a-b
a=a-b
print("after swapping a=%.2f, b=%.2f" %(a,b))
