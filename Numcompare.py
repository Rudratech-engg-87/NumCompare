a=float(input("Enter 1st no. : "))
b=float(input("Enter 2nd no. : "))
c=float(input("Enter 3rd no. : "))

if a>b and a>c:
    print(a,"is greater than both ",b,c)
elif b>a and b>c:
    print(b,"is greater than both ",a,c)
elif c>a and c>b:
    print(c,"is greater than both ",a,b)
elif a==b and a==c:
    print("all values are equal")
elif a==b and a!=c:
    print(a, "and",b,"are both equal")
elif a==c and a!=b:
    print(a, "and",c,"are both equal")
else :
    print(b,"and",c,"are equal")
    
