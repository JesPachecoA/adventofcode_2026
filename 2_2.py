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

pattern='roygbv'
#we can use almost the same code changing very little, since the perfect order can be easily defined by:
neworder='rvbgyo'
#so we will simply use a vector of tuples with this new order and sort it
unprocessed_points=input().strip()
points=[]
for c in unprocessed_points:
  points.append((neworder.find(c),c))
prev='r'
sol=0
points.sort()
for dump,c in points:
  #yes, this is STILL THE very lazy and poorly optimized way to solve this problem :P
  x=pattern.find(c)
  y=pattern.find(prev)
  if x<=y:
    x+=6
  sol+=(x-y)
  prev=c
print(sol)
#an interesting observation about this problem is that i first approached it by saying prev=points[0] and sol=pattern.find(points[0])
#this lead to any case starting with letter 'r' to have its solution be 6 points below the correct solution
#the part 1, being a string starting with letter 'b' and not rearranged, was correct even with this logic
#however, since now we're reordering the letters and putting 'r' on first place, that first approach would've lead to an error in part 2