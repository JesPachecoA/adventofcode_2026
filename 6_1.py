import sys
from math import * # use ** or pow
from builtins import pow
from collections import deque, Counter, defaultdict as dd
from heapq import *
from bisect import *
#from cmath import *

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

#bfs from each corner?
adj=[]
for line in sys.stdin:
  if len(line)<2:
    break
  s,ss=line.split('-')
  x=int(s)
  v=list(map(int,ss.split(',')))
  for y in v:
    while len(adj)<max(x,y)+1:
      adj.append([])
    adj[x].append(y)
    adj[y].append(x)
dq=deque()
visited=[False for _ in range(len(adj))]
for i in range(len(adj)):
  if len(adj[i])==2:
    dq.append(i)
    visited[i]=True
last=0
while dq:
  x=dq.popleft()
  last=x
  for y in adj[x]:
    if not visited[y]:
      visited[y]=True
      dq.append(y)
print(last)
#yes, it was dfs

#something for part 2 now
squaresize=0
for c in visited:
  if c:
    squaresize+=1
print(sqrt(squaresize))