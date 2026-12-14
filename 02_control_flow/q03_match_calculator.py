a = int(input("enter a : "))
b = int(input("enter b : "))

operator  = input("enter operator : ")

match operator:
    case "+" :
        print(f"Sum : {a+b}")
    case '-':
        print(f"Sub : {a-b}")
    case '*':
        print(f"multi : {a*b}")
    case '/':
        if b!=0:
            print(f"Div : {a/b}")
        else:
            print("cant divide by 0")
    case '%':
        if b!=0:
            print(f"rem : {a%b}")
        else:
            print("cant divide by 0")
    case '**':
        print(f"expo : {a**b}")
    case _:
        print("Invalid operator")