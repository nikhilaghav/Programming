def main():
    Ans = 0

    try:
        print("enter first number:")
        No1 = int(input())

        print("enter second number:")
        No2 = int(input())

        Ans = No1 / No2
        
        print("Divison is successful")
    
    except ZeroDivisionError as zobj:
        print("Exception occeured due to second operand is zero:",zobj)

    print("Result is:",Ans)

if __name__ == "__main__":
    main()    