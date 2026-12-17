def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    
    return sum(abs(a - e)**2 for a, e in zip(actual, forecast)) / len(actual)
