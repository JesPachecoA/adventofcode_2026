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

#this is not floodfill anymore
#also the robot was the @, not the S, thats my bad xd
#i can probably use floodfill from the start to simply paint how "bad" a tile is
#with that score, i will be able to tell which movements bring us closer to the end more easily
#this is not that bad of an idea, but the thing is that it can mess a few things up, im thinking of a very specific edge case
#ok i ran some calculations, i believe i can just brute force it relatively "easy"
#say we give each position of all the robots an ID, and we calculate the minimum number of moves needed to reach that ID
#this way we got a graph with at most (r*c)^@ vertices, with r and c being row and column, and @ being the number of robots
#this is messed up in the 2nd option, since its (r*c)^15, but lets yolo it idc

#if it doesnt work ill just add heuristic and call it a day
#or leave it running for 3-4 hours and pray xd

#yeah had to implement an heuristic :/

#not floodfill anymore but ill keep the name since i use it for the heuristic
def ff(v):
  d={}
  hp=[]
  vv=[]
  vsol=[]
  for i in range(len(v)):
    for j in range(len(v[0])):
      if v[i][j]=='@':
        vv.extend([i,j])
      if v[i][j]=='S':
        vsol.extend([i,j])
  ssol=tuple(vsol)
  mx=[0,0,1,-1]
  my=[1,-1,0,0]
  hs=[]
  for k in range(0,len(vsol),2):
    h=[[-1]*len(v[0]) for _ in range(len(v))]
    dq=deque()
    dq.append((vsol[k],vsol[k+1]))
    h[vsol[k]][vsol[k+1]]=0
    while dq:
      x,y=dq.popleft()
      for t in range(4):
        xx=x+mx[t]
        yy=y+my[t]
        if 0<=xx<len(v) and 0<=yy<len(v[0]) and v[xx][yy]!='#' and h[xx][yy]==-1:
          h[xx][yy]=h[x][y]+1
          dq.append((xx,yy))
    hs.append(h)
  def hh(s):
    return max(hs[j//2][s[j]][s[j+1]] for j in range(0,len(s),2))
  for j in range(0,len(vv),2):
    if hs[j//2][vv[j]][vv[j+1]]==-1:
      return -1
  vv=tuple(vv)
  heappush(hp,(hh(vv),0,vv))
  d[(vv)]=0
  while hp:
    f,step,nvv=heappop(hp)
    if step>d[nvv]:
      continue
    if nvv==ssol:
      return step
    for i in range(4):
      vv=list(nvv)
      for j in range(0,len(vv),2):
        vv[j]+=mx[i]
        vv[j+1]+=my[i]
      possible=True
      for j in range(0,len(vv),2):
        x,y=vv[j],vv[j+1]
        if x<0 or y<0 or x>=len(v) or y>=len(v[0]) or v[x][y]=='#':
          vv[j]-=mx[i]
          vv[j+1]-=my[i]
      if possible:
        vv=tuple(vv)
        if vv not in d or step+1<d[vv]:
          d[vv]=step+1
          heappush(hp,(step+1+hh(vv),step+1,vv))
  return -1

prevline='######################'
v=[]
sol=1
for line in sys.stdin:
  if len(line)<2:
    if len(prevline)<2:
      break
    else:
      sol*=ff(v)
      v=[]
  else:
    v.append([c for c in line.strip()])
  prevline=line
print(sol)
#yes it was A*, holy moly that was SO MUCH FASTER