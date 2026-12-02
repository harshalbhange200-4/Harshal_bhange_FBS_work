li = [18,25,36,47,58,69,80]
start = 0
end = len(li)-1
target = int(input('Enter the element you wany to search :'))

while (start <= end):
    mid = (start + end)//2
    if target == li[mid]:
        print('Element is found')
        break
    elif target > li[mid]:
        start = mid + 1
    else :
        end = mid - 1
else: print(f'{start} Element is not found.......')