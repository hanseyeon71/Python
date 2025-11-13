def sum_and_mul(a, b):
    return a+b, a*b

print(sum_and_mul(3,4))

sum, mul = sum_and_mul(3, 4)
print("%d : %d" % (sum, mul))