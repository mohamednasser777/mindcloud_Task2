import sys

def maximize_S(lists, M):
    dp = {0}  # Initialize with 0, representing the sum before any lists are processed
    
    for lst in lists:
        new_dp = set()
        for num in lst:
            for val in dp:
                new_val = (val + num * num) % M
                new_dp.add(new_val)
        dp = new_dp
    
    return max(dp)

while True :
 inp1=input()
 km=[int(num) for num in inp1.split()]
 if len(km) == 2 :break
 else : print("enter two space separated integers")

if km[0] < 1 or km[0] > 7 :
 sys.exit("invalid vallues for n 1->7") 

num=0
lists=[]
while num < km[0]:
 inp_lists=input()
 currentList=[int(i) for i in inp_lists.split()]
 lists.append(currentList)
 num+=1

for l in lists:
  if len(l)>7 :sys.exit("too much elements max 7")  

result=maximize_S(lists,km[1])
print(result)