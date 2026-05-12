# number = int(input("Enter a number to decide whether it's prime or not: "))


def isPrime(num):
    if num == 2:
        return 1
    for x in range(2, num):
        if num%x == 0:
            # print("not prime\n")
            return 0
    return 1
    # print("prime\n")

# isPrime(number)

primes = []

for x in range(2, 1000):
    if isPrime(x):
        primes.append(x)

print(primes)


## Factorizing the number to each primes
# primeFactors = []
# while number != 1:
#     for i in range(len(primes)):
#         if number%primes[i] == 0:
#             primeFactors.append(primes[i])
#             number = number / primes[i]
#             break

# print(primeFactors)

