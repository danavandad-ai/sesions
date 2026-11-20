def check_age(age):
    if age < 0 :
        raise ValueError ("age can´t be under zero")
    elif age > 100:
        raise ValueError("age can´t be over 100")

    return (age) 
print (check_age(101))