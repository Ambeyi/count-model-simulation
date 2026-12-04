import math,unittest
from distributions import profile

class DistributionTests(unittest.TestCase):
    def test_poisson_known(self):
        p,s=profile('poisson',2,maximum=2)
        self.assertAlmostEqual(p[0],math.exp(-2));self.assertAlmostEqual(p[1],2*math.exp(-2))
        self.assertEqual(s['variance'],2)
    def test_geometric_special_case(self):
        p,s=profile('negative_binomial',1,1,4)
        for k,v in enumerate(p): self.assertAlmostEqual(v,0.5**(k+1))
        self.assertAlmostEqual(s['tail_probability'],1/32)
    def test_zero_mean(self):
        for model in ['poisson','negative_binomial']:
            p,s=profile(model,0,2,4)
            self.assertEqual(p,[1,0,0,0,0]);self.assertIsNone(s['variance_to_mean'])
    def test_dispersion(self):
        _,s=profile('negative_binomial',4,2)
        self.assertEqual(s['variance'],12)
    def test_mass(self):
        for model in ['poisson','negative_binomial']:
            p,s=profile(model,4,2,100)
            self.assertAlmostEqual(sum(p),1,places=10)
    def test_window_zero(self):
        p,s=profile('poisson',3,maximum=0)
        self.assertEqual(len(p),1);self.assertAlmostEqual(s['tail_probability'],1-p[0])
    def test_invalid(self):
        for mu in [-1,float('nan'),float('inf'),1001]:
            with self.assertRaises(ValueError):profile('poisson',mu)
        for k in [-1,1.5,True,10001]:
            with self.assertRaises(ValueError):profile('poisson',1,maximum=k)
        for size in [0,-1,float('inf')]:
            with self.assertRaises(ValueError):profile('negative_binomial',1,size)
    def test_unknown(self):
        with self.assertRaises(ValueError):profile('unknown',2)

if __name__=='__main__':unittest.main()
