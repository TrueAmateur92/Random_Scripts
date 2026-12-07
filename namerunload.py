import time

def load():
    for i in range (1,101):
        print(f'\rLoading... {i}%',end='' ,flush=True)
        time.sleep(0.7)

print("What is your name? ")
name=input("> ")
load()
print(f'Welcome {name}! ')
