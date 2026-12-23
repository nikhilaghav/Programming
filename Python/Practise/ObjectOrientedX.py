class Arithmetic:
    def Addition(self,No1,No2):
        Ans = No1 + No2
        return Ans

    def Subtraction(self,No1,No2):
        Ans = No1 - No2
        return Ans
    
aobj = Arithmetic()

print("enter first number:")
value1 = int(input())

print("enter second number:")
value2 = int(input())

# Ret = Addition(aobj, value1,value2)
Ret = aobj.Addition(value1,value2)   
print("addition is:",Ret)

Ret = aobj.Subtraction(value1,value2) 
print("subtraction is:",Ret)
