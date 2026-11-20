def calculator():
        try:
            a=float(input("enter first number"))
            b=float(input("enter second number"))
            op=input("enter a operator")
            if op == "+":
                result=a+b
            elif op == "*":
                result=a*b       
            elif op == "/":
                result=a/b
            elif op == "-":
                result=a-b      
            else:
                raise ValueError("opator is not valid")
        except ValueError:
            print("enter a valid number")
        except ZeroDivisionError :
            print("you can not divide Zero")
        else:
            print(result)
        finally:
            print("end")
            
        
    

print (calculator())