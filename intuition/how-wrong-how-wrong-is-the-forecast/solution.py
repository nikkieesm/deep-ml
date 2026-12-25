def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    diff = []
    for i in range(len(forecast)):
        diff.append(actual[i] - forecast[i])

    result = 0
    for i in range(len(diff)):
        result += abs(diff[i])**2

    return result/len(diff)
