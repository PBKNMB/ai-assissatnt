import subprocess

choice = input("要打开什么程序？(记事本/计算器/画图)")
if choice == "记事本":
    subprocess.run(["notepad.exe"])
elif choice == "计算器":
    subprocess.run(["calc.exe"])
elif choice == "画图":
    subprocess.run(["mspaint.exe"])
else:
    print("不支持")

