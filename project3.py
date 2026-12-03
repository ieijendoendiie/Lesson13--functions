def add(P,Q):
    return P + Q
def sub(P,Q):
    return P-Q
def mult(P,Q):
    return P*Q
def divide(P,Q):
    return P/Q

print("Enter a choice:")
print("A: add")
print("B: subtract")
print("C: multiply")
print("D: divide")
ans = input("Select a choice: ")

num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
if ans == "A":
    print(f"{num1} + {num2} is {add(num1,num2)}")
elif ans == "B":
    print(f"{num1} - {num2} is {sub(num1,num2)}")
elif ans == "C":
    print(f"{num1} * {num2} is {mult(num1,num2)}")
elif ans == "D":
    print(f"{num1} / {num2} is {divide(num1,num2)}")
else:
    print("ERROR")
