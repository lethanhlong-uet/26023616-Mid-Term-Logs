a1,b1,c1,a2,b2,a3=map(int,input().split())
a=(a1+b1+c1+(a2+b2)*2+a3*3)/10
print(f'{a:.1f}')