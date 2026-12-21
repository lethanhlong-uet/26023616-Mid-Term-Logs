x0,y0=map(float,input().split())
R=float(input())
x1,y1=map(float,input().split())
kc=((x0-x1)**2+(y0-y1)**2)**(1/2)
if kc==R:
  print('A('+str(x1)+','+str(y1)+') nam tren duong tron')
elif kc<R:
  print('A('+str(x1)+','+str(y1)+') nam trong duong tron')
else:
  print('A('+str(x1)+','+str(y1)+') nam ngoai duong tron')