'''
Assigment 1
1 == 1!  == 1
2 = 2!  == 2
145 = 1! + 4! + 5!  == 145
googol : 10^100
40585 = 4! + 0! + 5! + 8! + 5!  == 40585
'''

for num in range(1, 50000):
    sum, num1 = 0, num
    while num1>0:
        factorial , i = 1, num1 % 10
        for j in range(1, i + 1):
            factorial *= j
        sum += factorial
        num1 //= 10

    if sum == num:
        print(num)

'''
Assignment 2
Pascal's Triangle
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
1 6 15 20 15 6 1
1 7 21 35 35 21 7 1
'''

l1 = []
l2 = []
n = 8
for i in range(n):
    l1 = [1]
    if i == 0:
        continue
    else:
        for j in range(1, i):
            l1.append(l2[j-1] + l2[j])
        l1.append(1)
    print(*l1)
    l2 = l1.copy()