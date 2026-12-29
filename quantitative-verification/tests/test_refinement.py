from pathlib import Path
import sys
import unittest
import json
import subprocess

folder=Path(__file__).resolve().parents[1]/'scripts'
sys.path.insert(0,str(folder))
from check_refinement import assess


class RefinementTest(unittest.TestCase):
    def test_known_balance(self):
        out=assess([.9375,.984375,.99609375,.9990234375])
        self.assertEqual(len(out),2)
        for row in out:
            self.assertAlmostEqual(row['observed_order'],2.)
            self.assertAlmostEqual(row['conditional_limit'],1.)

    def test_nonbinary(self):
        self.assertAlmostEqual(assess([27,9,3],3.)[0]['conditional_limit'],0)

    def test_decreasing(self):
        self.assertAlmostEqual(assess([4.125,4.03125,4.0078125])[0]['conditional_limit'],4.)

    def test_no_unfounded_limit(self):
        for series,label in [([0,0,0],'unresolved'),([1,1.5,1.4],'reversal'),([1,2,4],'not_shrinking')]:
            r=assess(series)[0]
            self.assertNotIn('conditional_limit',r)
            self.assertEqual(r['signal'],label)

    def test_precision(self):
        self.assertEqual(assess([1.2,1.1,1.09],resolution=.02)[0]['signal'],'unresolved')

    def test_decimal_resolution_boundary(self):
        for series in ([1.20, 1.10, 1.09], [0.9, 1., 1.01], [-1.2, -1.1, -1.09]):
            row = assess(series, resolution=.01)[0]
            self.assertEqual(row['signal'], 'unresolved')
            self.assertNotIn('conditional_limit', row)
        self.assertEqual(assess([1.2, 1.1, 1.089], resolution=.01)[0]['signal'], 'shrinking')

    def test_reject(self):
        for seq,r in [([1,2],2),([1,2,3],1),([1,2,float('nan')],2),([1e308,-1e308,1],2)]:
            with self.assertRaises(ValueError):assess(seq,r)

    def test_cli(self):
        p=subprocess.run([sys.executable,'-B',folder/'check_refinement.py','0.9375','0.984375','0.99609375'],
                         check=True,capture_output=True,text=True)
        self.assertEqual(json.loads(p.stdout)['windows'][0]['conditional_limit'],1.)


if __name__=='__main__':
    unittest.main()
