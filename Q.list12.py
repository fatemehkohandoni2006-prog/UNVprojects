n= input()
b=input()
n=list(n)
b=list(b)
c=len(b)
for i in range(len(n)):
        if n[i:c+i]==b:
            n[i:c+i]='*'*c
x=''
for i in n:
    x+=i
print(x)
