j = input("jumin number : ")

if   j.split('-')[1][0] == '1' or j.split('-')[1][0] == '3': print("Man")
elif j.split('-')[1][0] == '2' or j.split('-')[1][0] == '4': print("Woman")
else: print("Other?")

if    0 <= int(j.split('-')[1][1:3]) <=  8: print("Seoul")
elif  9 <= int(j.split('-')[1][1:3]) <= 12: print("Busan")
elif 56 <= int(j.split('-')[1][1:3]) <= 64: print("jeolla-namdo")
else: print("Out of range(0 ~ 85)")
