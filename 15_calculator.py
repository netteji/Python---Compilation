# Calculator

a,b=8,2
op="*"
print({"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,"/":lambda:a/b}[op]())
