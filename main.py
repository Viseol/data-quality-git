def check_missing(data):
    return sum(x is None for x in data)


data = [100, 200, None, 300, None]

def check_duplicates(data):
    return len(data) - len(set(data))

def check_volume(history, today, threshold=0.2):
    if not history:
        return False
    average_volume = sum(history) / len(history)
    if average_volume == 0:
        return False
    volume_change = abs(today - average_volume) / average_volume
    return volume_change > threshold


def check_negative(data):
    pass
def my_new_function(data):
    pass

print(check_missing(data))
