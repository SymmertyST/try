import numpy as np
#注释   z=input("?")  
# \n  \  r'  print  input len  eval  exec  abs  char
print("dog\ncat") ; print(repr("dog\ncat")) ; print('let\'s go') ;print(r'let\'s go')
m='strong' ; print(f'he is {m}')

print(len("ABCDE".encode("UTF-32"))) ; print(len("ABCDE".encode("UTF-8")))
print(abs(-2),abs(2))
print(ord('A'),chr(65))
h='hello' ; j='world' ; s=eval('h+j') ; print(s)
h='hello' ; j='world' ; exec('s=h+j') ; print(s)
q="i am strong" ; print(repr(q))
k=59 ; assert 20<k<29 ; print(k)

a=12345 ; b=[int(i) for i in str(a)] ; print(b)
a=['1', '2', '3', '4', '5'] ; b=int(''.join([str(i) for i in a])) ; print(b)

a=[1,2,3,4]
for i in a: print(i,end='')
a='weare' ; print(a[0])
# a=input("?")[6]  获取第7位

print(111,0b111,0o111,0x111)
print(12_113_11)
print(5^9)
print(~-7)

########  bytes
b1=bytes() ; b2=b'' ; b3=b'hello' ;b4=bytes('love',encoding='utf-8') ; b5=bytes('视频',encoding='utf-8')
print(b1,b2,b3,b3[1],b3[2],b3[1:2],b4,b5)
bb=b5.decode('utf-8')
print(bb)
#########   %
a=123 ; b='weak'
print('he is %s'%a) ; print('he is %s'%b)
print('he is %e'%a)
print('he is %o'%a) ; print('he is %x'%a)
print('he is %9x'%a)
c=123.1234 ; print('he is %9.3f'%a,'he is %09.3f'%a)

### list  in  append  copy  clear  count  index  insert  pop  remove  reverse  sort  tuple
a=list("12345")+list("678")
print(a[7:4:-2])  
print(a[::2]) 
print(a[2:5])

print('+'*5+'-'*6)

A=[['a',[1]],['b',[2]],['c',[3]]]
if ['b',[2]] in A :print(1)

b=['a','b','c','d'] ; b[2:3]=list('efgh');print(b)
c=[1,2,3,4,5] ; c [2:3]=[7,8,9] ;print(c)
d=[1,2,3,4] ; d[1:3]=[] ; print(d)
a=[1,2,3] ;a.append(4);print(a)
b=a.copy() ;b[1]=9 ;print(a,b)
a.clear() ;print(a)
a=[1,2,'2','v',5,5,5] ;print(a.count(5))
o=['a','b','e'] ; print(o.index('e'))
d=[1,2,3,4,5] ; d.insert(4,'y') ; print(d)
d=[8,7,6,5] ; d.pop(2) ; print(d) ; d.pop() ; print(d) 
d=[8,7,'f','p',5] ; d.remove(8) ; print(d) 
d=['a',1,2,'t'] ; d.reverse() ; print(d)
d=[4,2,4,7,8,9] ; d.sort() ; print(d)
d=[4,2,4,7,8,9] ; e=sorted(d) ; print(e)
d=['ad','strong','q'] ; d.sort(key=len); print(d)

a=[[0 for i in range(5)] for j in range(5)]

#######   format
a="{2},{1},{1},{0}".format("l","o","f") ; print(a)
a="{w},{},{},{c}".format(5,2,w=0,c=1) ; print(a)

a="it is {w}".format(w=5) ; print(a)
a="it is {w:f}".format(w=5) ; print(a)
a="it is {w:.3f}".format(w=5) ; print(a)
a="it is {w:b}".format(w=5) ; print(a)

print('{0:<5.3f}\n{0:^5}\n{0:>5}'.format(9))
print('{0:<5}\n{1:^5}\n{2:>4}'.format(9,7,-3))
print("{:=^11}".format("q"))
print("{:6b}".format(8))
#  center  find  join  lower  replace  split  strip  translate  map
a="h e l l o";  print(a.center(20))
a="h e l l o";  print(a.find('l')) ;a="h e l l o";  print(a.find('l',5))
g=['1','t','3','er'] ; h='+' ; print(h.join(g))
o='Empiric' ; print(o.lower()) 
o='he is weak' ; print(o.replace('weak','strong'))
o='1-2-3-4' ; print(o.split('-'))
o="   he is idiot   " ; print(o.strip())
a=map(np.sin,[1,2,3,4]) ; print([i for i in a])

a=str.maketrans('qrd','ase')
o="hd ir wdak" ; print(o.translate(a))

######  元组  集合
a=[1,2,3] ;print(tuple(a))
print((2+6,)*5) ; print((2+6)*5)
a=1,2,3,4 ; print(a[1]) ; print(a[1:3])
a=[1,2,3] ; print(set(a))
##############
#  dict
a=[('weak','strong'),('no',5)] ; b=dict(a) ; print(b)
a=dict(weak='strong',no=5) ; b=dict(a) ; print(b)
a={'A':2,'B':3,'C':'weak'}  ; print("he is {C}".format_map(a))
a={} ; a['name']='him' ; a['age']=20 ; print(a)
a={} ; a['name']='him' ; a['age']=20 ; print(a) ; d=a.clear() ; print(a)
a={'name':'him','age':20,'s':['w','z']} ; b=a.copy()  ; b['s'].remove('z') ; print(b)
a={}.fromkeys(['wolf','dog']) ; print(a)
a={}.fromkeys('wolf','dog') ; print(a)

a={'A':34,'B':'WE'}  ; print(a.items()) ; print(a.pop('B')) ; print(a)
v=a.items() ; print(('A',34) in v)
a={'A':34,'C':'WE','B':0} ; print(a.popitem()) ; print(a)
a={'A':34,'B':0} ; a.setdefault('B',0) ; print(a) ; a.setdefault('C','E') ; print(a)
a={'A':34,'B':0} ; b={'B':'w'} ; a.update(b) ; print(a)
a={} ; a['t']=1 ; a['p']='w' ; print(a) ; print(a.values())
a=dict.fromkeys(['q','p']) ; print(a)
b=dict.fromkeys(['q','p'],'foo') ; print(b)

a='age:%(A)s,price:%(P)9.2f,name:%(N)s' ; b={'A':'11','P':500,'N':'symmetry'}
print(a%b)

p={'a':12,'b':22,'c':34}
q=min(p.values())
u=min(zip(p.values(),p.keys()))
print(q) ; print(u)

p={'a':12,'b':22,'c':34}
q1=[i for i in p.items()]
q2=[i for i in p]
q3=dict((i,j) for i,j in p.items() )
print(q1)
##########
import math as fo ; print(fo.sqrt(3))
x,y,z,=1,2,3 ; print(x,y,z)
x,y,z,=1,2,3 ; x,y=y,z ; print(x,y,z)
v=(1,2,3) ; x,y,z=v ; print(v)
c,q,*a=[3,4,5,66,5] ; print(a)
i="a s x l z c d g" ; e,*r,j=i.split() ; print(r)
x=8; x*=2 ; x+=3 ; print(x)
print(5==5)
x=t=[2,3] ; y=[2,3] ; print(x==y) ; print(x is y) ; print(x is t)

###########  lambda
f1=lambda x:x*x
f2=lambda x,y:'y' if x>y else 'n'
print(f1(3)) ; print(f2(7,2))

a=[1,2,3,4] ; b=[2,5,3,4,3]
f1=map(lambda x,y: x+y,a,b)
f2=filter(lambda x:x>2 ,a)
print(list(f1)) ; print(list(f2))

############   if
if 9==0 : print(1) 
elif 8==2 : print(2)
else :print(5)
########  for
x=[1,2,3]
for x in x :
   print(x)

for i in range(0,3): print(i) ; print(i+1)
u=[12,3,4,5] 
for i in range(len(u)) : print(i)
r=['a','b','c'] ; s=[1,2,3] ; f=zip(r,s) ; print(list(f))

r=['a','b','c',4,5,0]  ;i=0 ; 
for p in r :
   if p=='c':
     r[i]=7
     i=i+1
print(r)

for p in range(3,0,-2):print(p)

r=[]
for x in range(0,2):
    for y in range(0,2):
       r.append((x,y))
       print(x)

       
a=[[1,6,3,],[6,8,2],['we','t']]
s=[i for j in a for i in j]
print(s)

# x=4 ; del x ; print(x)
x=[1] ; exec('x.append(8)') ; print(x)

import math
a=[1,2,3,4]
for i,j in enumerate(a):
    a[i]=math.sin(j)
###########
f=[0,1]
for i in range(1,7):
    f.append(f[-1]+f[-2])
print(f)

x=1 ; print(callable(x)) ; print(callable(int))
##########  定义函数
def fib(a):
    b=[0,1]
    for i in range(a-2):
        b.append(b[-1]+b[-2])
    return b
print(fib(7))

def hello(name,greet='hello',p='!'):
    print('{},{}{}'.format(greet,name,p))
hello('joe','strong','?')
hello('joe')

def pr(a,*sh,s):
    print(a,sh,s)
    return
pr(1,2,3,s=4)

def pr(x,y,z=5,**sh):
    print(x,y,z) ;print(sh) 
    return
pr(1,2,p='q',h=1)

def ps(**sh):
    print("hello,{a},{b}".format_map(sh))
    return 
ps(a='s',b='f')
##   @
def f1(fn): 
    fn()
    print('a')
    return 'fff'
@f1
def f2():
    print('b')
print(f2)
##


def comp(ty):
    def square(n):
        return n*n
    def cube(n):
        return n*n*n
    if ty=='square':
        return square
    if ty=='cube':
        return cube
aa=comp('cube')
print(aa(4))

#########   魔法方法
class Per:
    def __init__(self,a,b,c):
        self.name=a
        self.sex=b
        self.hi=c
    def li(self):
        print('listen')
f1=Per(1,2,3)
print(f1.hi)


class P:
    def __init__(self,a):
       self.item=a
    def __getitem__(self,b):
       return self.item.get(b)
    def __len__(self):     
        return (len(self.item))
    def __setitem__(self,key,value):
        self.item[key]=value
fo=P({'q':1,'w':2,'e':3})
fo['r']='strong'
print(fo['w'])
print(len(fo))


class Fib:
    def __init__(self,n):
        self.f=1
        self.s=1
        self.len=n
    def __next__(self):
        if self.len ==0:
            raise StopIteration
        self.f,self.s=self.s,self.f+self.s
        self.len-=1
        return self.f
    def __iter__(self):
        return self
p=Fib(7)
for i in p:
    print(i)

def squ(a):
    for i in a:
        yield i*i
o=[1,2,3,4,5]
p=squ(o)
print(next(p))
print(next(p))
#for i in p:
#  print(i)


class P:
    def __init__(self,lis):
        self.lis=lis
        self.nu=len(lis) 
    def __iter__(self):
        return self
    def __next__(self):
        if self.nu==0:
            raise StopIteration
        else:
            self.nu=self.nu-1
        return self.lis[self.nu]
fib=P('asdf')
print(list(fib))

class P:
    def __init__(self):
        self.a=0
        self.b=1
    def __iter__(self):
        return self
    def __next__(self):
        self.a,self.b=self.b,self.a+self.b
        return self.a
fib=P()
for f in fib:
    if f>100:
        print(f)
        break

class F:
    def info(self):
        print(self.a1)
class G:
    def inf(self):
        print(self.a2)
class A(F,G):
    pass
p=F()
p.a1=999
print(p.info())

class F:
    def __init__(self,w):
        self.name=w

def spell(self):
    print(self.name)

p=F('us')
F.new=spell
p.new()

#######  枚举
from enum import Enum
# 定义一个枚举类
class Color(Enum):
   RED = 1
   GREEN = 2
   BLUE = 3
print(Color(2))
# 动态创建枚举类

xx= Enum('d', {'A': 1, 'B': 3, 'C': 7})
print(xx.A) 
print(xx(3)) 

########    heap
from heapq import *
he=[] ; d=[2,5,9,8,3]
for n in d:
    heappush(he,n)
print(he) ; print(heappop(he))
w=[3,6,1,4] ; heapify(w) ; heapreplace(w,2.5) ; print(w)

from collections import deque
q=[4,5,6,7,8] ; q=deque(q) ; q.rotate(3) ; print(q)

#######    time
import time
s=time.gmtime() ; t=time.localtime() ; w=time.time() ; print(w)
time.sleep(1)#print(s[2])#print(s.tm_wday)#print(time.strftime('%Y年%m月%d日%H时%M分%S秒，%A'))
print(time.strftime('%Y年%m月%d日%H时%M分%S秒，%A',time.gmtime()))
print(time.strptime('2025年11月22日08时03分02秒','%Y年%m月%d日%H时%M分%S秒'))
print(time.localtime(time.mktime(s)))
print(time.mktime((2026,3,12,15,30,0,0,0,0)))


#######   random
import random ; from random import *
s1='hellohi' ; s2=[1,2,3,4]
#print(random.random())  print(randrange(1,11,2))  print(choice(s1))  print(random.randint(0,10))
#ss=random.sample(s1,3)
shuffle(s2) ; print(s2)
v=random.uniform(2,66) ; print(v)
q=[1,2,6,4] ; print(random.choices(q,[100,1,1,12],k=1))


#######    file
a=open(file="minecraft.txt",mode="r")
m=a.readlines()
for i in m:
    print(i)
a.close()

a=open("minecraft.txt","a")
#a.write("gg")
a.close()

a=open("minecraft.txt","r")
#print(a.read(2)) ; print(a.read(3)) ; print(a.tell())
for i in [1,2]:
    print(a.readline(),end='')
import pprint
print( )
pprint.pprint(open('minecraft.txt').readlines())
a.close

from pathlib import *
pp=PurePath('D','ff\ggg/d','if/\g') ; print(pp)

#########  turtle
import turtle as tl
tl.color('blue','red')
tl.pencolor('green')
tl.pensize(5)
tl.speed(10)
for i in range(0,4):
    tl.forward(100)
    tl.left(90) 
tl.penup()
tl.goto(-50,-50)
tl.pendown()
tl.goto(0,0)
tl.seth(90)
tl.goto(0,100)
tl.circle(100)
tl.begin_fill()
for i in range(30):
    tl.pensize(2)
    tl.fd(200)
    tl.left(70)
tl.end_fill()   
tl.done()

####     异常
try:
    x=input("?")
    print(eval(x))
#   except (ZeroDivisionError,ValueError)
except (ZeroDivisionError,ValueError) as d:
    print(d)

while 1:
    try:
        x=int(input("?"))
        y=6/x
        print(y)
    except:
        print('wrong')
    else:
        break

try :
    a=3
    if 9/a == 3:
        raise ZeroDivisionError('stupid')
except Exception as e:
    print(e)




#  WARNING: The script f2py.exe is installed in 'C:\Users\scghh\AppData\Roaming\Python\Python38\Scripts' which is not on PATH.
#Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
