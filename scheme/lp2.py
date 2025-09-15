prev = 1
curr = 2
sum = 0
while curr <= 1000000000:
    if curr % 2 == 0:
        sum += curr
        
    temp = prev
    prev = curr
    curr = curr + temp
    
print(sum)