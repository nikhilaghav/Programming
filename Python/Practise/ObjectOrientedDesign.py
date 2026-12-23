class Arithmetic:
    def __init__(self,A,B):
        self.No1 = A
        self.No2 = B
        
    def Addition(self):
        Ans = self.No1 + self.No2
        return Ans

    def Subtraction(self):
        Ans = self.No1 - self.No2
        return Ans

print("enter first number:")
value1 = int(input())

print("enter second number:")
value2 = int(input())

aobj = Arithmetic(value1,value2)

Ret = aobj.Addition()   
print("addition is:",Ret)

Ret = aobj.Subtraction() 
print("subtraction is:",Ret)
