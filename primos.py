import math
from math import sqrt
# take in the number
n = input()
values = list(map(int, n.split()))
length = len(values)
k = 0
flag = []
for number in values:
    i = 2
    primo = True

    if number == 2:
        primo = True
    elif number < 2:
        primo = False
    else:
        while  i <= math.floor(sqrt(number)):
            if(number%i ==0):
                primo = False
                break
            i = i + 1
    if primo:
        flag.append(k)

    k = k+1
product = values[flag[0]]*values[flag[1]]
print(product)
