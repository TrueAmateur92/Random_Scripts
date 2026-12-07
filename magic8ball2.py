import random

def luckyNumber(getNumber):
    if getNumber == 1:
        print("Wow... That's perfect luck. Literally 1 in a 100 stuff ")
    elif getNumber> 90:
        print("Can't get any worse ")
    elif getNumber> 50:
        print("Having a rough day? ")
    elif getNumber > 10:
        print("Oh...Shit luck ")
    elif getNumber > 1:
        print("Lucky but not lucky enough ")


print("Hello there, what's your name?")
username=input("> ")
print(f"Think you're lucky? let's put that to the test {username}!")

luck=random.randint(1,100)
fortune=luckyNumber(luck)
print('{}{}'.format(fortune, username))
            


