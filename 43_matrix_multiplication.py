# Matrix Multiplication

a=[[1,2],[3,4]]
b=[[5,6],[7,8]]
for i in range(2):
    print([a[i][0]*b[0][j]+a[i][1]*b[1][j] for j in range(2)])
