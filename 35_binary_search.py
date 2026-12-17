# Binary Search

a=[5,1,3,2,4]
a.sort()
lo,hi=0,len(a)-1
while lo<=hi:
    m=(lo+hi)//2
    if a[m]==3: print(m); break
    if a[m]<3: lo=m+1
    else: hi=m-1
