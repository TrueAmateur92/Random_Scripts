supplies=['pens','staplers','flame-throwers','binders']
for i in range(len(supplies)):
    print('Index ' +str(i)+ ' in supplies is: '+ supplies[i])

for i, supply in enumerate(supplies, start=1):
    print(f'\nIndex {i} in supplies is: {supply}')
    
