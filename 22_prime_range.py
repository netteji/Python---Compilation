# Prime Range

for n in range(2,31):
    prime=n>1 and all(n%i!=0 for i in range(2,int(n**0.5)+1))
    if prime: print(n)
