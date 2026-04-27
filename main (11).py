'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

n=6
for i in range(1,n):
    for j in range(1,n):
        if(j==1 or i==1 or i==n-1 or i==n//2):
            print("*",end="")
        else:
            print(" ",end="")
    
        
    print()