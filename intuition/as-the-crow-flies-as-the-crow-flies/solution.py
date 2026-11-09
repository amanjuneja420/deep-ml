import math

def distance(a, b):
    sum = 0
    for x,y in zip(a,b):
        sum = sum + (x-y)**2

    dist = math.sqrt(sum)
    return dist
    
