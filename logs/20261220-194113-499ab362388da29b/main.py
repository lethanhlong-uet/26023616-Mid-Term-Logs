a=input()
k=int(input())
ket_qua=''
for i in range(k):
  can_chua=k-1-i
  vung_tim=a[:len(a)-can_chua]
  so_max=max(vung_tim)
  ket_qua+=so_max
  a=a[a.index(so_max)+1:]
print(ket_qua)  
  