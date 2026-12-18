import unittest, random
from median import sorting, heaps
class Tests(unittest.TestCase):
    def test_examples(self):
        cases=[([1,3,5,2,8,7,4],3,[3,3,5,7,7]),([1,2,3,4],2,[1.5,2.5,3.5]),([5]*4,2,[5]*3),([-5,-2,-8],2,[-3.5,-5]),([2,4,6],1,[2,4,6]),([3,1,2],3,[2]),([5,4,3,2,1],3,[4,3,2]),([-10**12,10**12],2,[0])]
        for a,w,e in cases:
            for f in (sorting,heaps,lambda a,w:heaps(a,w,True)):
                self.assertEqual(f(a,w),e)
    def test_invalid(self):
        for a,w in [([],1),([1],0),([1],2)]:
            for f in (sorting,heaps):
                with self.assertRaises(ValueError): f(a,w)
    def test_random(self):
        r=random.Random(82)
        for n in range(1,60):
            a=[r.randint(-5,5) for _ in range(n)]
            for w in range(1,n+1):
                for cleanup in (False,True): self.assertEqual(heaps(a,w,cleanup),sorting(a,w))
    def test_adversarial(self):
        for a in (list(range(2000)),list(range(2000,0,-1)),[0,1]*1000):
            for w in (1,10,101,2000):
                for cleanup in (False,True): self.assertEqual(heaps(a,w,cleanup),sorting(a,w))
if __name__=='__main__': unittest.main(verbosity=2)
