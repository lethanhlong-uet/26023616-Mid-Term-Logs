def process_scores(data): 
  rong=(0.0,[])
  if data==[]:
    return rong
  dic=dict(data)
  tong=0
  for i in dic:
    tong+=dic[i]
  trung_binh=tong/len(dic)
  lst=[]
  for i in dic:
    if dic[i]>=int(trung_binh):
      lst.append(i)
  lst.sort()    
  return(trung_binh,lst)
  

data = eval(input())
print(str(process_scores(data)).replace("'",'"'))