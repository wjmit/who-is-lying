"""Each case: exactly one sentence is false. World = start floor of each person + who was on each ride.
A sentence is a possible answer if a world exists where it is false and every other sentence and record is true."""
from itertools import combinations, product
F='BG1234R'
def T(s): h,m=s.split(':'); return int(h)*60+int(m)
def worlds(people, rides):
    for st in product(F,repeat=len(people)):
        pos=dict(zip(people,st))
        def rec(i,pos,hist):
            if i==len(rides): yield hist; return
            t,a,b,n=rides[i]
            here=[p for p in people if pos[p]==a]
            for c in combinations(here,n):
                q=dict(pos)
                for p in c:q[p]=b
                yield from rec(i+1,q,hist+[(T(t),q,set(c))])
        yield from rec(0,pos,[(0,pos,set())])
def at(w,p,t):
    r=None
    for tt,pos,_ in w:
        if tt<=T(t): r=pos[p]
    return r
def stay(w,p,f,a,b): return at(w,p,a)==f and all(pos[p]==f for t,pos,_ in w if T(a)<=t<=T(b))
def rode(w,p,t): return any(tt==T(t) and p in c for tt,_,c in w)
C={}
C['cake']=dict(people=['hugo','mabel','oskar','priya'],
 rides=[('3:04','3','R',1),('3:09','4','G',2),('3:17','R','3',1),('3:20','G','R',1),('3:25','R','2',1)],
 rec=[lambda w:at(w,'oskar','3:11')=='R',lambda w:at(w,'mabel','3:22')=='G',lambda w:at(w,'hugo','3:23')=='G'],
 say={'hugo1 desk whole half hour':lambda w:stay(w,'hugo','G','3:00','3:30'),
  'mabel1 down with priya':lambda w:rode(w,'mabel','3:09') and rode(w,'priya','3:09'),
  'mabel2 still cafe 3:20':lambda w:at(w,'mabel','3:20')=='G',
  'oskar1 up just after three':lambda w:rode(w,'oskar','3:04'),
  'oskar2 home by 3:20 and stayed':lambda w:stay(w,'oskar','3','3:20','3:30'),
  'priya1 was at mabels at three':lambda w:at(w,'priya','3:00')=='4',
  'priya2 LIE cafe until 3:30':lambda w:stay(w,'priya','G','3:10','3:30')})
C['guitar']=dict(people=['hugo','kit','mabel','priya'],
 rides=[('7:05','4','G',1),('7:09','B','3',1),('7:15','3','1',1),('7:20','2','B',1),('7:27','G','4',1),('7:33','1','B',1)],
 rec=[lambda w:at(w,'mabel','7:14')=='G', lambda w:at(w,'priya','7:24')=='B', lambda w:at(w,'kit','7:38')=='B'],
 say={'hugo1 lobby never left':lambda w:stay(w,'hugo','G','7:00','7:40'),
  'hugo2 saw mabel come out of lift':lambda w:rode(w,'mabel','7:05'),
  'mabel1 home at seven':lambda w:at(w,'mabel','7:00')=='4',
  'mabel2 one trip down one up':lambda w:sum(rode(w,'mabel',r) for r in('7:05','7:09','7:15','7:20','7:27','7:33'))==2,
  'priya1 in flat until took washing down':lambda w:stay(w,'priya','2','7:00','7:19') and rode(w,'priya','7:20'),
  'priya2 laundry empty':lambda w:not any(at(w,p,'7:20')=='B' for p in('hugo','kit','mabel')),
  'kit1 in laundry at seven':lambda w:at(w,'kit','7:00')=='B',
  'kit2 LIE didnt leave laundry till 7:30':lambda w:stay(w,'kit','B','7:00','7:30')})
def case3(fast):
  s=lambda t:'9:%02d'%(int(t[2:])-fast)
  return dict(people=['hugo','kit','mabel','oskar','priya'],
 rides=[('9:03','4','G',1),('9:08','3','G',1),('9:11','2','B',1),('9:13','G','1',1),('9:17','G','R',1),('9:24','R','3',1),('9:28','G','4',1),('9:41','B','R',2)],
 rec=[lambda w:at(w,'kit',s('9:16'))=='G',lambda w:at(w,'oskar',s('9:25'))=='G',lambda w:at(w,'mabel',s('9:35'))=='G'],
 say={'hugo1 basement 9:00-9:40':lambda w:stay(w,'hugo','B','9:00','9:40'),
  'hugo2 up with priya found':lambda w:rode(w,'hugo','9:41') and rode(w,'priya','9:41'),
  'priya2 up with hugo':lambda w:rode(w,'hugo','9:41') and rode(w,'priya','9:41'),'priya1 hugo there when I came down':lambda w:rode(w,'priya','9:11') and at(w,'hugo','9:11')=='B',
  'kit0 took chips home':lambda w:rode(w,'kit','9:13'),'kit1 once home stayed':lambda w:len([1 for _,_,c in w if 'kit' in c])<=1,
  'mabel1 home by half past':lambda w:stay(w,'mabel','4','9:30','9:45'),
  'mabel2 first down':lambda w:rode(w,'mabel','9:03'),
  'oskar1 came down 9:08':lambda w:rode(w,'oskar','9:08'),
  'oskar2 LIE still in cafe 9:25':lambda w:at(w,'oskar','9:25')=='G'})
C['roof']=case3(10); C['roof, if you miss the fast till']=case3(0)
for n,c in C.items():
    W=[w for w in worlds(c['people'],c['rides']) if all(r(w) for r in c['rec'])]
    sat=[];all_true=0
    for w in W:
        f=[k for k,v in c['say'].items() if not v(w)]
        if not f: all_true+=1
        if len(f)==1: sat.append((f[0],w))
    print(n,'| all-true worlds',all_true,'| possible lies',{k:sum(1 for a,_ in sat if a==k) for k in {a for a,_ in sat}})
    for k,w in sat[:2]:
        print('   ',k,w[0][1],[(t//60*100+t%60,sorted(c)) for t,_,c in w[1:]])
