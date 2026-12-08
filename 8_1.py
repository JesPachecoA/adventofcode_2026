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

#i imagined the password start to be a much larger number, this should be rather easy
#for this problem im not parsin in the code, i just copied the needed parameters into a txt and copied them
s=input().strip()
vs=[c for c in s]
start=readi()
length=readi()
stretch=1
while len(vs)<start+length+10:#i put 10 as a safety measure, it wont raise the cost by much
  dq=deque()
  for i in range(stretch-1,stretch*2-1):
    dq.append(vs[i])
  stretch+=1
  while dq:
    vs.append(dq.pop())
for i in range(start-1,start+length-1):
  print(vs[i],end='')