citys = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']

tmp = []
long_citys = []
short_citys = []

for x in citys:
    tmp.append(len(x))

for y in citys:
    if len(y) == max(tmp): long_citys.append(y)
    elif len(y) == min(tmp): short_citys.append(y)
    else: pass

for z in long_citys:
    print("Long Name City : " + z)

print("Short Name City :", end=" ")
for z in short_citys:
    print(z, end= " ")
print("\n")