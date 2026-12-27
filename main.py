def check_missing(data):
    return sum(x is None for x in data)


data = [100, 200, None, 300, None]

def check_duplicates(data):
    return len(data) - len(set(data))

print(check_missing(data))
