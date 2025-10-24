import math

#finding the area of circle and square

print("finding the area of circle and square")
r=float(input("the radius of the circle="))
c=math.pi*(r**2)
print("area of the circle=",c)
s=float(input("the side of the square="))
a=(s**2)
print("area of the square=",a)

#find the greatest no.

print("find the greatest number")
a=float(input("enter the A value:"))
b=float(input("enter the B value:"))
c=float(input("enter the C value:"))
if a>=b and a>=c:
    greater=a
elif b>=c and b>=a:
    greater=b
else:
    greater=c
print("the greater value is:",greater)

#to find SI of principal amount

print("finding the simple interest of principal amount")
p=float(input("enter the principal amount:"))
n=float(input("enter the time(in years):"))
r=float(input("enter the rate of interset(%):"))
s_i=(p*n*r)/100
print("the simple interset of principal amount is:",s_i)

#to find the given no. is +ve,-ve,neutral

print("find the given value is positive,negative or neutral")
value=float(input("enter the calculating value:"))
if value>0:
    result="positive"
elif value<0:
    result="negative"
else:
    result="neutral"
print("the entered value is:",result)

#calculate the yr is leap yr or not

print("calculate the year is leap year or not")
x=float(input("enter the year:"))
if (x%4)==0:
    year="a leap year"
else:
    year="not a leap year"
print("the entered year is",year)

#checking bank balance
y=float(input("enter the amount:"))
if y>0:
    balance="positive"
elif y==0:
    balance="zero"
else:
    balance="negative"
print(balance)

#to find area and perimeter of rectangle

l=float(input("length of rectangle:"))
b=float(input("breath of rectangle:"))
area=l*b
print("area of the rectangle",area)
perimeter=2*(l+b)
print("perimeter of rectangle",perimeter)

#accepting a no. and displaying its squares and roots

p=float(input("enter the number:"))
s=p**2
print("square value of number:",s)
r=math.sqrt(p)
print("square root value of number:",r)

#to check no.is odd or even using bitwise operator

o_e=float(input("enter the number:"))
if(o_e%2)==1&1:
    entry="given number is odd"
else:
    entry="given number is even"
print(entry)

#multiply a no. by two using left shift

l_s_num=87
result=l_s_num<<1
print("number",l_s_num,"is changed(multiply by 2)into",result,"after using left shift")

#compare two lists using == and is

r_v=[65, 434, 352486]
t_y=[54, 352, 536577]
print("while compared two lists usung ==",r_v==t_y)
v_r=[43, 547, 434574]
y_t=[54, 574, 643578]
print("while compared two lists using is",r_v is t_y)

#to check if no. in a list

d=[75486, 4576587, 453457, 4345]
print(56898 in d)















