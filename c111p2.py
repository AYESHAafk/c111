def cube(no):
    return no*no*no

def bythree(num):
    if num%3==0:
        return cube(num)
    else:
       return False
    
print(bythree(9))
print(bythree(4))

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
    
print(factorial(1))
print(factorial(6))