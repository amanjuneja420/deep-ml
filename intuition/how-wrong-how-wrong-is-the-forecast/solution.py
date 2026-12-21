def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    ans = 0
    for x,y in zip(forecast,actual):
        ans += (x-y)**2
    return ans/len(actual)
