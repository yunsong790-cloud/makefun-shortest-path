import sys,glob,os,heapq

def rd():
    fs=glob.glob('/input/*')
    return open(fs[0],encoding='utf-8').read() if fs else sys.stdin.read()

def wr(s):
    os.makedirs('/output',exist_ok=True)
    fs=glob.glob('/input/*')
    open('/output/'+(os.path.basename(fs[0])[:-3]+'.out' if fs else 'out'),'w').write(s)

def main():
    d=list(map(int,rd().split()))
    i=0;n=d[i];m=d[i+1];q=d[i+2];i+=3
    adj=[[] for _ in range(n)]
    for _ in range(m):
        u=d[i];v=d[i+1];w=d[i+2];i+=3
        adj[u].append((v,w))
    qs=[(d[i+2*j],d[i+2*j+1]) for j in range(q)];i+=2*q
    groups={}
    for idx,(s,t) in enumerate(qs): groups.setdefault(s,[]).append((t,idx))
    res=[-1]*q
    INF=float('inf')
    for s,ts in groups.items():
        want={}
        for t,idx in ts: want.setdefault(t,[]).append(idx)
        left=len(want)
        dist=[INF]*n; dist[s]=0
        h=[(0,s)]
        while h and left:
            dd,u=heapq.heappop(h)
            if dd>dist[u]: continue
            if u in want:
                for idx in want.pop(u): res[idx]=dd
                left-=1
            for v,w in adj[u]:
                nd=dd+w
                if nd<dist[v]:
                    dist[v]=nd; heapq.heappush(h,(nd,v))
    wr('\n'.join(map(str,res)))

main()
