dragon=[]

def strCount(strlist):
    for indstr in strlist:
        numero= len(indstr)

        dragon.append(numero)
    return dragon

somelist=['aaa','bbbb','ccecc','seaaes','jujij','ege']
print(strCount(somelist))
