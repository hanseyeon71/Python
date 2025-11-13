def sum(a, b):
    return a + b

def safe_sum(a, b):
    if type(1) != type(b):
        print("더할수 없습니다.")
        return
    else:
        result = sum(a, b)
    return result