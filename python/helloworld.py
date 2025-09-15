def isPrime(num):
    if num < 4:
        return True
    for i in range(2, num, 1):
        if num % i == 0:
            return False
    return True

def sumRange(nums):
    acc = 0
    for num in nums:
        acc += num
    return acc

def sumEvenRange(nums):
    sum = 0
    for num in nums:
        if num % 2 == 0:
            sum += num
            
    return sum

def sumOddRange(nums):
    sum = 0
    for num in nums:
        if num % 2 == 1:
            sum += num
            
    return sum