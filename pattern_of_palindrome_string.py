a=input("Give any palindrome string")
n=int(input("Number of chareter in string:"))
for i in range(n):
    for j in range(n):
        if i==n-1 or i==0 or i==j or i+j==n-1:
            print(a[j],end=" ")
        else:
            print(" ",end=" ")
    print()
