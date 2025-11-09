a=int(input("enter value:"))
b=int(input("enter value2:"))
c=int(input("enter value3:"))

avg=(a+b+c)/3
if avg>a and avg>b and avg>c:
    print("%d is greater than %d,%d,%d,"%(avg,a,b,c))
elif avg>b and avg>b:
    print("%d is greather than %d,%d"%(b,a,c))
elif avg>a and avg>c:
    print("%d is greater than %d,%d"%(c,a,b))   
elif avg> b and avg>c:
    print("%d is greater than %d,%d"%(a,b,c))
elif avg>a:
    print("%d is greater than %d"%(a,c))
elif avg>b:
    print("%d is greater than %d"%(b,c))
elif avg>c:
    print("%d is greater than %d"%(c,a))
else:
    print("invalid input") 
