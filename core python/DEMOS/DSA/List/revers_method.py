# using revers
#1. using bulid function  
# li = [1,2,3] 
# li.reverse()
# print(li)

#2. using slicing
# print(li[::-1])

#3. bruth force way
li = [18,23,56,35,78]
left = 0
right = len(li)-1
print(f'Before reversing the list {li}')
while left <= right: 
    li[left],li[right]=li[right],li[left]
    left += 1
    right -= 1
print(f'After reversing the list {li}')


