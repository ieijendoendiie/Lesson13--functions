def area(P,Q):
    return P*Q
def perimeter(P,Q):
    return P*2+Q*2
ask = input("What u want? area of square of perimeter of square?")
num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
if ask == "area":
    print(f"The area is: {area(num1,num2)}")
else:
    print(f"The perimeter is: {perimeter(num1,num2)}")