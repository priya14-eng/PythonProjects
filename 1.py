d="priya"
print(d)

#to find length of word
d="priya"
print(len(d))

#index of chart,to find particular letter
print(d[2])

#slicing,to cut particular letter in a word
print(d[0:4])

#replacing, replace another word
print(d.replace("pri","ya"))

#striping, remove space in a given variables
print(d.strip())

#upper and lower case, change the word into caps and small
print(d.upper())
print(d.lower())

#to check spelling or important words in sentence
a="I play cricket"
b="cricket" in a
print(b)

#concatenation,to combine two or more words into single word
a="deepak"
b="priya"
print(a+""+b)

#combine single letter into one word
m,n=["d""e""e","p""r""i"]
print(m+""+n)
print(m[0])
print(n[0])

#formating, to find missed numbers in statement
s="i am {} years old and i was born on {}"
age=26
year=1998
print(s.format(age,year))

#arithmetic operation
a=14
b=18
print(a+b)sum
print(a-b)subtract
print(a*b)multiply
print(a/b)divide
print(a%b)to find value two nos are divided
print(a**b)to find power value
print(a//b)to find quotient value

#comparision operator
p=7
q=4
print(p==q)equal
print(p!=q)not equal
print(p<q)less than
print(p>q)greater than
print(p<=q)less than equal
print(p>=q)greater than equal

#assingment operators
d=32
print("d=",d)
d+=2
print(d)
d-=2
print(d)
d*=4
print(d)
d/=9
print(d)
d//=0.3
print(d)
d**=6
print(d)
d%=4
print(d)

#logical operators
d=18
print(d<20 and d<22)to find whether given data is greater than or less than
print(d>10 and d>15)
print(d<10 and d>20)
print(not(d<10))


#membership operators
d="priya"
print("priya" in d)to find some name or letter in given data
print("pri" in d)
print("peri" in d)

#identity operators
a=[2187]
b=[3**7]
print(a)both data has same value but represent differently
print(b)
print(a is b)
print(b is not a)

#bitwise operator
a=7
b=4
print(a&b)
print(a|b)
print(a^b)

#largest value
while(1):
    a,b,c = int(input("A:")), int(input("B:")), int(input("C:"))
    if a>b and a>c:
        print("Greater is:",a)##print(a if (a>b and a>c) else (b if(b>a and b>c) else c))
    elif b>c and b>a:
        print("Greater is :",b)
    else:
        print("Greter is :",c)


##########print(a if (a>b and a>c) else (b if(b>a and b>c) else c)) 
        
##########a,b,c = map(int,input().split())
##########print(a,b,c)"""


        




        
