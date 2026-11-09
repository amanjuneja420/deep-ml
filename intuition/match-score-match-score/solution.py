def match(taste, movie):
    
    sum = 0
    for x,y in zip(taste, movie):
        sum = sum + (x*y)
    
    return sum
