def lcs_length(X,Y):
    m,n=len(X),len(Y)
    c_arr=np.zeros((m+1,n+1),dtype=int)
    
    for i in range(1,m+1):
        for j in range(1,n+1):
            if X[i-1]==Y[j-1]:
                c_arr[i,j]=c_arr[i-1,j-1]+1
            else:
                c_arr[i,j]=max(c_arr[i-1,j],c_arr[i,j-1])
    return c_arr,c_arr[m,n]

def lcs_print(X,m,n,c_arr):
    #base case
    if (m==0 or n==0):
        return
    #Recursive case
    if (c_arr[m,n]==c_arr[m-1,n]):
        lcs_print(X,m-1,n,c_arr) #go up
    elif (c_arr[m,n]==c_arr[m,n-1]):
        lcs_print(X,m,n-1,c_arr)#go up
    else:
        #it was a match in X,Y
        lcs_print(X,m-1,n-1,c_arr)
        print(X[m-1],end=' ')
    

X='ABCB'
Y='BDCAB'
m=len(X)
n=len(Y)
c_arr,length=lcs_length(X,Y)
print(length)
lcs_print(X,m,n,c_arr)