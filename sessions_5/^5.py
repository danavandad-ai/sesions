a = input("enter number 1 :")
b = input("enter number 2 :")
c = input("enter number 3 :")


def max_of_three(a,b,c):
    max= 0

    if a >= b:
        max = a
    elif b > a:
        max = b

    if max < c:
        max = c

    return (max)
print(max_of_three(a,b,c))