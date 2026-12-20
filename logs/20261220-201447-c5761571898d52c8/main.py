danh_sach_khoang=eval(input().strip())
danh_sach_hoi=eval(input().strip())
ket_qua=[]
for so in danh_sach_hoi:
  ngan_nhat=-1
  for dau, cuoi in danh_sach_khoang:
    if dau <= so<= cuoi:
      do_dai=cuoi - dau +1
      if ngan_nhat == -1 or do_dai< ngan_nhat:
        ngan_nhat=do_dai
  ket_qua.append(ngan_nhat)
print(ket_qua)  
  