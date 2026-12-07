import time

for i in range(1,101):
    password=input()
    if password =="adelani1992":
        print(f'\rLoading... {i}%',end='',flush=True)
        time.sleep(0.04)
    else:
        print("Wrong password")
        continue
