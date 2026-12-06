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

#i honestly dont know how to use the code of part 1 in this 2nd part xd
#unlike previous days, it feels like a completely different problem

#i think i can try and construct this by starting on one corner, and building an entire matrix from there
#once that matrix is built, i can rotate and mirror the matrix to try and adjust it to the coordinates in the input

#i went back to the part 1 code and found the size of the square, it being 41x41, this will be useful to build it
#41x41 is roughly 1600 cells on the grid, which is honestly small, so we can use some unoptimized but easier to code algorithms
#my idea is to first put a corner cell on the top left corner, and then start building row by row from there
#for each square, i'll go through the entire adj matrix, and place a number only if its top and left cell can be connected to it
#this is a heavily inefficient build method i believe but it works (i hope)
#then i'll just do a check function for the places of the given coordinates and a rotation and mirror function for the matrix

#this basically means bfs is useless yippie  

#more heavily unoptimized code yayyy (got tired doing the matrix construction so i'll do the rest the lazy way :P)
def checkorientation(m):
  x1=30
  y1=47
  r2x=29
  r2y=-18
  r3x=5
  r3y=9
  for i in range(41):
    for j in range(41):
      if m[i][j]==1:
        x2=j+r2x
        y2=i+r2y
        x3=j+r3x
        y3=i+r3y
        if max(x2,y2,x3,y3)>=41 or min(x2,y2,x3,y3)<0:
          break
        for ii in range(41):
          for jj in range(41):
            if m[ii][jj]==2026:
              print(y1+(ii-i), x1+(jj-j))
  return

def mirrormatrix(m):
  newm=[[0 for _ in range(41)] for _ in range(41)]
  for i in range(41):
    for j in range(41):
      newm[41-1-i][j]=m[i][j]
  return newm

def rotatematrix(m):
  newm=[[0 for _ in range(41)] for _ in range(41)]
  for i in range(41):
    for j in range(41):
      newm[41-1-i][j]=m[j][i]
  return newm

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
matrix=[[-1 for _ in range(41)] for _ in range(41)]
mpossible=[[[] for _ in range(41)] for _ in range(41)]#to not search through every single value every time, since its insanely slow
visited=[False for _ in range(len(adj))]
for i in range(len(adj)):
  if len(adj[i])==2:
    matrix[0][0]=i
    visited[i]=True
    for x in adj[i]:
      mpossible[0][1].append(x)
      mpossible[1][0].append(x)
    break
for i in range(41):
  for j in range(41):
    if i==0 and j==0:
      continue #we already placed the corner
    for k in mpossible[i][j]:
      if visited[k]:
        continue
      #this edge thing is to make sure that we're not placing a vertex on a position we shouldn't
      edges=4
      if j==40 or j==0:
        edges-=1
      if i==40 or i==0:
        edges-=1
      if edges!=len(adj[k]):
        continue
      if j>0:
        if i>0 and matrix[i][j-1] in adj[k] and matrix[i-1][j] in adj[k]:
          matrix[i][j]=k
          if i+1<41:
            for x in adj[k]:
              mpossible[i+1][j].append(x)
          if j+1<41:
            for x in adj[k]:
              mpossible[i][j+1].append(x)
          visited[k]=True
          break
        elif matrix[i][j-1] in adj[k]:
          matrix[i][j]=k
          if i+1<41:
            for x in adj[k]:
              mpossible[i+1][j].append(x)
          if j+1<41:
            for x in adj[k]:
              mpossible[i][j+1].append(x)          
          visited[k]=True
          break
      elif i>0 and matrix[i-1][j] in adj[k]:
        matrix[i][j]=k
        if i+1<41:
            for x in adj[k]:
                mpossible[i+1][j].append(x)
        if j+1<41:
            for x in adj[k]:
                mpossible[i][j+1].append(x)        
        visited[k]=True
        break
#pretty long code tbh, can probably be optimized, AI surely knows how to do so, but using AI removes the fun of these problems :P
for i in range(2):
  for j in range(4):
    matrix=rotatematrix(matrix)
    checkorientation(matrix)
  matrix=mirrormatrix(matrix)

#actual first hard problem wow, that was not easy
#i could've probably coded it better ngl, but GGs
#also not that many comments compared to other solves because i was struggling, i still need to study a bit more about graphs '^^