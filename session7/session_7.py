try:
    X=int(input("enter number"))
    print (X*2)
except ValueError as e:
    print("error :" ,e)
except ZeroDivisionError:
    print ("dividing zero is inpossible")
finally:
    print("end")