n = int(input("请输入一个整数N:"))
total = 1
for i in range(1,n+1):
    total = total + i
print(f"1到{n}的和是：{total}")