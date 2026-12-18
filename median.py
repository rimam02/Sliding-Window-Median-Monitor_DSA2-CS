from collections import deque
import heapq

def validate(a,w):
    if not isinstance(w,int) or not 1 <= w <= len(a):
        raise ValueError('Window must be between 1 and the number of readings.')

def sorting(a,w):
    validate(a,w)
    out=[]
    for i in range(len(a)-w+1):
        s=sorted(a[i:i+w]); m=w//2
        out.append(s[m] if w%2 else (s[m-1]+s[m])/2)
    return out

def heaps(a,w,cleanup=False,stats=None):
    validate(a,w)
    lo,hi=[],[]; side={}; active=deque(); sizes=[0,0]; out=[]; peak=0
    def prune(h):
        while h and h[0][1] not in side:
            heapq.heappop(h)
    def move(src,dst,k):
        prune(src)
        v,i=heapq.heappop(src)
        heapq.heappush(dst,(-v,i)); side[i]=1-k
        sizes[k]-=1; sizes[1-k]+=1
    def balance():
        prune(lo); prune(hi)
        while sizes[0]>sizes[1]+1: move(lo,hi,0)
        while sizes[0]<sizes[1]: move(hi,lo,1)
        prune(lo); prune(hi)
    for i,v in enumerate(a):
        if len(active)==w:
            old=active.popleft(); sizes[side.pop(old)]-=1; balance()
        k=0 if not lo or v<=-lo[0][0] else 1
        heapq.heappush(lo if k==0 else hi,(-v if k==0 else v,i))
        side[i]=k; sizes[k]+=1; active.append(i); balance()
        peak=max(peak,len(lo)+len(hi))
        if cleanup and len(lo)+len(hi)>2*w:
            lo[:]=[x for x in lo if x[1] in side]; heapq.heapify(lo)
            hi[:]=[x for x in hi if x[1] in side]; heapq.heapify(hi)
        if len(active)==w:
            out.append(-lo[0][0] if w%2 else (-lo[0][0]+hi[0][0])/2)
    if stats is not None: stats['peak_heap_entries']=peak
    return out
