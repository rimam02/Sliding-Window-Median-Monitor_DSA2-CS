import csv, random, time, statistics, platform, sys
from pathlib import Path
from median import sorting, heaps

def run():
    p=Path(__file__).parent/'results'; p.mkdir(exist_ok=True)
    rows=[]; rng=random.Random(82)
    for n in (1000,5000,20000):
        for kind in ('random','increasing','duplicates'):
            a=([rng.randint(-100000,100000) for _ in range(n)] if kind=='random' else list(range(n)) if kind=='increasing' else [rng.randint(0,5) for _ in range(n)])
            for w in (10,100,500):
                expected=sorting(a,w)
                for name,f in [('sorting',sorting),('lazy heaps',heaps),('bounded heaps',lambda a,w:heaps(a,w,True))]:
                    times=[]
                    for _ in range(3):
                        t=time.perf_counter(); result=f(a,w); times.append(time.perf_counter()-t)
                        assert result==expected
                    stats={}
                    if name!='sorting': heaps(a,w,name=='bounded heaps',stats)
                    rows.append(dict(n=n,distribution=kind,w=w,approach=name,median_ms=round(statistics.median(times)*1000,4),peak_heap_entries=stats.get('peak_heap_entries',''),correct=True))
    with (p/'benchmark.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    (p/'environment.txt').write_text(platform.platform()+'\n'+sys.version+'\nSeed 82; 3 runs; median runtime; validation outside timed region. Heap entries are a storage proxy, not bytes.\n')
    try:
        import matplotlib.pyplot as plt
        for name in ('sorting','lazy heaps','bounded heaps'):
            subset=[r for r in rows if r['distribution']=='random' and r['w']==500 and r['approach']==name]
            plt.plot([r['n'] for r in subset],[r['median_ms'] for r in subset],marker='o',label=name)
        plt.xlabel('Number of readings'); plt.ylabel('Median runtime (ms)'); plt.title('Random readings, window = 500'); plt.legend(); plt.tight_layout(); plt.savefig(p/'runtime.png'); plt.close()
    except ImportError: print('Install matplotlib to generate graph.')
    print('Benchmark saved in',p)
if __name__=='__main__': run()
