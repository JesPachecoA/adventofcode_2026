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

#first thing i notice is that all strings in the input are incredibly short
#this means i can use another easy and fast to implement algorithm (again xD)
sol=0
for line in sys.stdin:
  if len(line)<2:
    break
  line=line.strip()
  #saw one string without '?' so i guessed i didnt have to use the printer in this case
  #since answer was too low, im trying again by removing this part of the code
  #if '?' not in line:
    #continue
  #yes, that was the issue, glad it was such an easy fix
  for i in range(len(line)):
    temp=[]
    correctlen=True
    for j in range(i+1):
      temp.append('?')
    for j in range(len(line)):
      k=j%(i+1)
      if line[j]=='?':continue
      if temp[k]=='?':
        temp[k]=line[j]
      elif temp[k]!=line[j]:
        correctlen=False
        break
    if correctlen:
      sol+=i+1
      break
print(sol)
