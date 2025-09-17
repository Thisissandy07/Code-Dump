n = int(input('enter a number'))
x = 1
while x <= n:
    for i in range (2,x):
        if x%i == 0:
            i += 1
            break





        if x % i != 0:

            print(x)
    x += 1
