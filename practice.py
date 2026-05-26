
def even(x):
    for i in range(1,x+1):
       if i%2==0:
           print(i)
def odd(x):
    for i in range(1,x+1):
        if i%2==1:
            print(i)
def fun(n):
    print("1.Odd/n 2.Even")
    op=int(input("Enter your option: "))
    if op==1:
        odd(n)
    elif op==2:
        even(n)
    else:
        print('Error')
fun(n)




