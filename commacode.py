def comma_code(list_items):
    if len(list_items)==0:
        return ""
    if len(list_items)==1:
        return str(list_items[0])

    return ', '.join(map(str, list_items[:-1])) +' and '+str(list_items[-1])

spam=['apple','banana','pineapple','papaya']
print(comma_code(spam))
