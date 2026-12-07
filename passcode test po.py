prompt=('> ')
while True:
    print('Who are you?')
    name = input(prompt)
    if name != 'Ade':
        continue
    print('Hello, Ade. Please enter the password. (It is a fish.)')
    password= input(prompt)
    if password=='swordfish':
        break
print('Access Granted')
    
