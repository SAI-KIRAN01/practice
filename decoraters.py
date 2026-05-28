def Dec(func):
    def inner(x,y):
        if isinstance(x,int) and isinstance(y,int):
            print("sending integers")
            func(x,y)
        elif isinstance(x,str) and isinstance(y,str):
            print("sending strings")
            func(x,y)
        else:
            print("invalid inputs")
    return inner
@Dec
def fun2(a,b):
    print(str(a)+str(b))
fun2("hello","hi")


def valid(func):
    def inner():
        user=input("user: ")
        psd=input("password: ")

        if user=="root" and psd=="12345":
            result=func()
            return result
        else:
            return "incorrect username or password"
    return inner

@valid
def secure_file():
    return "secure file"
f= secure_file()
print(f)