import sys
from math import * # use ** or pow
from builtins import pow
from collections import deque, Counter, defaultdict as dd
from heapq import *
from bisect import *
from cmath import *

sys.setrecursionlimit(10**5)
buf,drint = sys.stdin.buffer, lambda *args, **kwargs: None
# buf= open("in.in", "rb") # debug input
drint=print # debug output

def input():
  bytes = buf.readline()
  if bytes: return bytes.decode().strip()
  else: exit() #raise EOFError()
def readi(): return int(input())
def readl(): return [int(a) for a in input().split()]
def reads(): return [str(a) for a in input().split()]


#the start is a much larger number, we cant use the easy method anymore
#here are some small tests i did

#to see how many iterations we'd need
'''
toreach=10**14
suma=0
curr=0
while suma<toreach:
  curr+=1
  suma+=curr
print(curr)
'''

#to try and look for a pattern in letter positions
'''
s='abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc'
d={}
for i in range(len(s)):
  c=s[i]
  if c not in d:
    d[c]=[]
  d[c].append(i)
print()
'''

#to try and find a pattern on the iterations on the smaller scale problem
'''
s=input().strip()
vs=[c for c in s]
start=readi()
length=readi()
stretch=1
while len(vs)<start+length+10:
  dq=deque()
  for i in range(stretch-1,stretch*2-1):
    dq.append(vs[i])
  stretch+=1
  print(''.join(dq))
  while dq:
    vs.append(dq.pop())
for i in range(start-1,start+length-1):
  print(vs[i],end='')
'''

#theres a pattern indeed, since the dq basically removes the first element and inserts 2 new ones in each operation
#now its only a matter of finding how the 2 element insertion works, which can probably be done by constructiong the string
#the two added are the ones that follow the chain, we start with the simple 1 character, then we add the 2 that follow, and remove the first character, and so on
#with the first test i did i discovered that with an augment on 1 on each step, we just need up to around 1.4*10^7 dqs, this geing we'll need at most 3*10^7 characters to reconstruct the entire dq sequence
#3*10^7 is a value we can handle
#since the dq repeats itself, we can simply treat each index of the dq as the target number
#we'll test this with the 3 test cases we have (base part 1, base part 2, and solved part 1)

s=input().strip()
vs=[c for c in s]
start=readi()
length=readi()
obj1=start-2-len(s)+100000000000000
obj2=obj1+length
dq=deque()
dq.append(vs[0])
idx=1
aux=10
while obj1>=0:
  if len(vs)<3*10**7:
    vs.extend(dq)
  dq.pop()
  dq.appendleft(vs[idx])
  idx+=1
  dq.appendleft(vs[idx])
  idx+=1
  if obj1-len(dq)<=0:
    if obj2>=len(dq):
      dq2=dq.copy()
      dq2.pop()
      dq2.appendleft(vs[idx])
      idx+=1
      dq2.appendleft(vs[idx])
      idx+=1
      dq.extend(dq2)
    for i in range(obj1,obj2):
      print(dq[i],end='')
    break
  else:
    obj1-=len(dq)
    obj2-=len(dq)

#very fun problem today i really enjoyed having to try a few uncommon techniques to solve it ^^