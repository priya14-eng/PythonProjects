"""#Swaping two no's without using 3rd variable

a=int(input("Enter the value of A:"))
b=int(input("Enter the value of B:"))
a=a+b
b=a-b
a=a-b
print("Now the value of A:",a)
print("Now the value of B:",b)

#To classify a person's age

d=int(input("Enter person's age:"))
if a<13:
    age="child"
elif 13<=a<60:
    age="adult"
else:
    age="senior citizen"
print("The person's age is classified:",age)

#To check the given character is vowel or consonant

m=str(input("Enter the character:"))
n={'a','e','i','o','u'}
if m in n:
    c="vowel"
else:
    c="consonant"
print("The given character is a:",c)

#To find roots of quadratic eqn using if-else

import cmath
a=float(input("enter the coefficient value of a:"))
b=float(input("enter the coefficient value of b:"))
c=float(input("enter the coefficient v alue of c:"))
d=(b**2)-(4*a*c)
e=2*a
r1=(-b-cmath.sqrt(d))/d
r2=(-b+cmath.sqrt(d))/d
if a==0:
    print("this is not a quadratic eqn")
else:
    r1,r2
    print("the roots are:",r1,r2)"""

#To find largest among three no's

a=float(input("Enter the A value:"))
b=float(input("Enter the B value:"))
c=float(input("Enter the C value:"))
if a>b:
    if a>c:
        print("The largest number is A and the value is:",a)
    else:
        print("The largest number is C and the value is:",c)
else:
    print("The largest number is B and the value is:",b)
       
        


    
            

 
