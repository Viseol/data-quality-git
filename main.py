def check_missing(data):
    return sum(x is None for x in data)


data = [100, 200, None, 300, None]

print(check_missing(data))