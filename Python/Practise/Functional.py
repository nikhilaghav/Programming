Addition = lambda No1,No2: No1 + No2

Subtraction =lambda No1,No2: No1 - No2
    
print("enter first number:")
value1 = int(input())

print("enter second number:")
value2 = int(input())

Ret = Addition(value1,value2)
print("addition is:",Ret)

Ret = Subtraction(value1,value2)
print("subtraction is:",Ret)
