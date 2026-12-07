import time


def loadout():
    for i in range(1,101):
        print(f'\rLoading, Just a minute...{i}%',end='',flush=True)
        time.sleep(0.02)

prompt='>> '

print("Type in your username ")
username=input(prompt)
loadout()

print(f'\nWelcome to mini reader {username}!')
print("\nType in a filename.")
filename=input(prompt)

with open(filename,"r") as p:
    print(p.read())

