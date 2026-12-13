def process_scores(data): 
  dic=dict(data)
  tong=0
  for i in dic:
    tong+=dic[i]
  trung_binh=tong/len(dic)
  lamtron=f'{trung_binh:.1f}'
  lst=[]
  for i in dic:
    if dic[i]>trung_binh:
      lst.append(i)
  return(int(lamtron),lst)
  

data = eval(input())
print(process_scores(data))