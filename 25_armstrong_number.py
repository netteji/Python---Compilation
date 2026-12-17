# Armstrong Number

n=153
s=str(n)
print(sum(int(d)**len(s) for d in s)==n)
