nums = []
num1 = input("input num1 : ")
nums.append(int(num1))
num2 = input("input num2 : ")
nums.append(int(num2))

maxnum = max(nums)
print(maxnum)

if maxnum % 2 == 0: print("even number")
else: print("odd number")