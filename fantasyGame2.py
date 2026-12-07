import pprint

inv = {'gold coin': 42, 'rope':1}
dragonLoot = ['gold coin', 'dagger', 'gold coin', 'gold coin']

def addToInventory(inventory, addedItems):
    for k in addedItems:
        inventory.setdefault(addedItems, 0)
        inventory[addedItems]+=1
    return inventory


inv=addToInventory(inv,dragonLoot)
pprint.pprint(addToInventory(inv, dragonLoot))
