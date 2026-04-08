import subprocess
print("=" * 50)
print("正在获取系统信息 (systeminfo)...")
print("=" * 50)
result1 = subprocess.run(["systeminfo"],capture_output=True,text=True,encoding='gbk')
lines= result1.stdout.split('\n')
for line in lines[:200]:
    print(line)
print("\n" + "=" * 50)
print("正在获取进程列表 (tasklist)...")
print("=" * 50)
result2 = subprocess.run(["tasklist"],capture_output=True,text=True,encoding='gbk')
lines2 = result2.stdout.split('\n')
for line in lines2[:300]:
    print(line)
