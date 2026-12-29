import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest


SCRIPT=Path(__file__).resolve().parents[1]/'scripts/check_revision.py'


class RevisionTest(unittest.TestCase):
    def compare(self,a,b,terms=(),status=1):
        with tempfile.TemporaryDirectory() as temp:
            first=Path(temp)/'原文 1.md'
            second=Path(temp)/'revision.tex'
            first.write_text(a,encoding='utf-8')
            second.write_text(b,encoding='utf-8')
            p=subprocess.run([sys.executable,'-B',SCRIPT,first,second,'--json',*terms],
                             text=True,capture_output=True)
            self.assertEqual(p.returncode,status,p.stderr)
            self.assertEqual(first.read_text(encoding='utf-8'),a)
            self.assertEqual(second.read_text(encoding='utf-8'),b)
            return json.loads(p.stdout)['changes']

    def test_fluent_revision(self):
        self.compare('We observed a decrease in error from 5.1 to 4.8 mm [2].',
                     'Error fell from 5.1 to 4.8 mm [2].',status=0)

    def test_hidden_change(self):
        found=self.compare('Only 12 paired observations suggest a 0.3 mm change.',
                           'The 12 observations prove a 0.3 cm change.',('--term','paired'))
        self.assertTrue({'quantity','qualification','term:paired'} <= {r['kind'] for r in found})

    def test_reordered(self):
        x=self.compare('A: 20%  B: 30%', 'A: 30%  B: 20%')
        self.assertEqual(x[0]['change'],'reordered')

    def test_scientific(self):
        for a,b in [('p < 0.05','p > 0.05'),('−2.3e−4','+2.3e−4'),('5 °C','5 °F'),
                    ('5 ± 2','5 ± 3'),('上升2个百分点','上升2%'),('50 mm','50 m')]:
            self.assertEqual(self.compare(a,b)[0]['kind'],'quantity')

    def test_latex(self):
        x=self.compare('Title\n'+r'See \citep{lin}, $x+y$ and \ref{fig:a}.',
                       'Title\n'+r'See \citep{kim}, $x-y$ and \ref{fig:b}.')
        self.assertEqual({d['kind'] for d in x},{'formula','citation'})
        self.assertEqual(x[0]['before'][0]['line'],2)

    def test_qualifiers_and_repetitions(self):
        for a,b in [('未证实','证实'),('可能相关','确定导致'),('may improve','improves'),
                    ('[5] [5]','[5]'),('只核对两处','核对两处')]:
            self.assertTrue(self.compare(a,b))

    def test_known_limit(self):
        self.compare('Red 20%, blue 30%','Blue 20%, red 30%',status=0)

    def test_bad_input(self):
        p=subprocess.run([sys.executable,'-B',SCRIPT,'absent.md','absent.txt'],capture_output=True)
        self.assertEqual(p.returncode,2)


if __name__=='__main__':
    unittest.main()
