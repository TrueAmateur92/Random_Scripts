def maxNumber(list):
    max=list[0]

    for a in list:
        if a>max:
            max=a

    return max


list1=[1,15,4,24,232,12,566,87,56,34,9567,23,4344]
print(maxNumber(list1))
