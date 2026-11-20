def make_a_diconary():
    produkts={}
    count= int(input("number of produkts"))
    for i in range (count):
        produkt_name = input("name of produkt")
        produkt_price = int(input("enter produkt price"))
        produkts[produkt_name]=produkt_price
    return (produkts)
my_dict=make_a_diconary()
print(my_dict)

def min_price(dict):
    sum=0 
    for i in dict.values():
        sum += i
    avg= sum / len(dict)
    return(avg)
print(min_price(my_dict))

def search(dict,name):
    if name in dict :
        print(f"{name} is aveileble")
    else :
        print("not found")
my_name= input("enter produkt name")
print(search(my_dict,my_name))