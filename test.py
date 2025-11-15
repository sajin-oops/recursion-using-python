def count(n):
    if n == 0:
        return
    print(n)
    count(n-1)

count(4)
'''
O/P

4
3
2
1

'''