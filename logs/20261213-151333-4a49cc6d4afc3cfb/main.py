a,b,c=map(int,input().split())
if a>0 and b>0 and c>0 and a<b+c and b<a+c and c<a+b:
  if a==b==c:
    print('Tam giac deu')
  elif a==b or b==c or c==a:
    print('Tam giac can')
  else:
    print('Tam giac thuong')
else:
  print('Khong phai tam giac')