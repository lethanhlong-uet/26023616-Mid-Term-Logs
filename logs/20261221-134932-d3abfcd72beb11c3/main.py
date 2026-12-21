x0,y0=map(float,input().split())
R=float(input())
x1,y1=map(float,input().split())
kc=((x0-x1)**2+(y0-y1)**2)**(1/2)
if kc==R:
  print('A('+str(f'{x1:.2f}')+',',str(f'{y1:.2f}')+') nam tren duong tron')
elif kc<R:
  print('A('+str(f'{x1:.2f}')+',',str(f'{y1:.2f}')+') nam trong duong tron')
else:
  print('A('+str(f'{x1:.2f}')+',',str(f'{y1:.2f}')+') nam ngoai duong tron')