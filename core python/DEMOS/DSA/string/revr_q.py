s1 = 'firstbit solution'
rev =''
#method one 
# for i in range(len(s1)-1,-1,-1):
#     rev = rev + s1[i]
# print(rev)
for ch in s1:
    rev = ch + rev
print(rev)

