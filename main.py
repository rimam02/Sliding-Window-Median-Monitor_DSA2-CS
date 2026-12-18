from median import sorting, heaps
import sys

def main():
    while True:
        print('\nSLIDING-WINDOW MEDIAN MONITOR\n1. Demo\n2. Custom readings\n3. Run tests\n4. Benchmark\n5. Exit')
        choice=input('Choice: ').strip()
        try:
            if choice=='5': break
            if choice=='3':
                import unittest, test_cases
                unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_cases)); continue
            if choice=='4':
                from benchmark import run
                run(); continue
            if choice=='1': a,w=[1,3,5,2,8,7,4],3
            elif choice=='2': a=list(map(int,input('Integer readings (space separated): ').split())); w=int(input('Window size: '))
            else: print('Invalid choice'); continue
            print('Readings:',a,'Window:',w)
            x=sorting(a,w); y=heaps(a,w); z=heaps(a,w,True)
            print('Sorting:',x,'\nLazy heaps:',y,'\nBounded heaps:',z,'\nAll match:',x==y==z)
        except ValueError as e: print(e)
if __name__=='__main__': main()
