# list 
# li = [8,18,14,46,48] #LIST
# print(li)

#direct traversing
# ra = range(1,11)
# ra = [1,2,33,32]
# print(ra)
# for i in (ra):
#     print(i)

# #indirect travershing 
# ra = range(1,11)
# ra = [1,2,33,32]
# print(ra)
# for i in range(len(ra)):
#     print(ra[i])

#we have to print largest element of list 
li = [15,33,22,4,56]
largele = li[0]
small = li[0]
for i in range(1,len(li)):
    if li[i] > largele :
        largele = li[i]
    if li[i] < small:
        small = li[i]
print(f'largest element from list ={largele}')
print(f'smallest element from list ={small}')




