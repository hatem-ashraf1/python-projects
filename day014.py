import math

def isPrime(n):
    if n == 1:
        return False
    for a in range (2, int(math.sqrt(n))+1):
        if n % a == 0:
            return False
    return True

# print(math.sqrt(16))
primes = []
for i in range(2, 1000000):
    if isPrime(i):
        primes.append(i)

print(primes)