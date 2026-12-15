def addition(no1,no2):
    result = 0 
    result =no1+no2
    return result

def substraction(no1,no2):
    result = 0 
    result =no1-no2
    return result

def multiplication(no1,no2):
    result =no1*no2
    return result


def division(no1,no2):
    result =no1/no2
    return result

   
def main():
    value1 = int(input("enter 1st number :"))
    value2 = int(input("enter 2nd number :"))

    ans = addition(value1,value2)
    print("addtion is :",ans)
    ans = substraction(value1,value2)
    print("substraction is :",ans)
    ans = multiplication(value1,value2)
    print("multipication is",ans)
    ans = division(value1,value2)
    print("division is",ans)

if __name__== "__main__":
 main()

    