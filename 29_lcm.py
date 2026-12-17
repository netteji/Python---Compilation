# Lcm

a,b=24,18
original=a*b
while b:
    a,b=b,a%b
print(original//a)
