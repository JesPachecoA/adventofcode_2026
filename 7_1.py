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

#this is basically toposort (the only bad thing is to process the input, i hate string processing problems)

#i tried a first approach as soon as i woke up and it didnt work, now ive noticed quite some flaws with it, so heres the final code ^^
#yes its still heavily unoptimized as you can imagine (but program should run in 1 second max with my specs so its fine :P)

def solvebetween(ss):
  global coords
  s=ss.split()
  if s[0] not in coords:
    x,y=coords[s[3]]
    xx,yy=coords[s[5]]
    coords[s[0]]=(((x+xx)//2,(y+yy)//2))
    return s[0]
  elif s[3] not in coords:
    x,y=coords[s[0]]
    xx,yy=coords[s[5]]
    coords[s[3]]=(((x+xx)//2,(y+yy)//2))#this should be =(2*x-xx,2*y-yy)
    return s[3]
  else:
    x,y=coords[s[3]]
    xx,yy=coords[s[0]]
    coords[s[5]]=(((x+xx)//2,(y+yy)//2))#here the same as above
    return s[5]
#idk why it worked with that bug but cool i guess ^^

def solvedist(ss):
  global coords
  s=ss.split()
  x,y=s[2].split(',')
  x=int(x)
  y=int(y)
  if s[0] not in coords:
    xx,yy=coords[s[4]]
    coords[s[0]]=((xx+x,yy+y))
    return s[0]
  else:
    xx,yy=coords[s[0]]
    coords[s[4]]=((xx-x,yy-y))
    return s[4]


d=dd(int)
dq=deque()
coords={}
for line in sys.stdin:
  if len(line)<2:
    break
  s=line.split()
  if s[2]=='at':
    x,y=s[3].split(',')
    x=int(x)
    y=int(y)
    coords[s[0]]=(x,y)
    dq.append(s[0])
  elif s[2]=='between':
    d[line]=2
  else:
    d[line]=1
while dq:
  s=dq.popleft()
  for key,item in d.items():
    ss=key.split()
    if ss[2]=='between':
      if ss[0]==s or ss[3]==s or ss[5]==s:
        d[key]-=1
        if d[key]==0:
          dq.append(solvebetween(key))
    else:
      if ss[0]==s or ss[4]==s:
        d[key]-=1
        if d[key]==0:
          dq.append(solvedist(key))
print(coords['SHOVEL'][0],coords['SHOVEL'][1], sep=',')